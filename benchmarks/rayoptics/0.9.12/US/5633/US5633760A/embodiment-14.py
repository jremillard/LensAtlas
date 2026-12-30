"""Zoom lens, 7 elements, 28.382 to 54.881 mm, f/4 to 7.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (10.6697, 6.711882),
    2: (6.0156, 19.078714),
    3: (3.0198, 34.471605),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-899.7, 1.354e-05, 2.047e-07, -7.638e-09, 7.882e-11),
    2: (11.13, 8.422e-05, 5.091e-07, -1.451e-08, 1.213e-10),
    11: (-7.527, 4.368e-05, 2.725e-07, 7.977e-11, 2.741e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-253.4924, 1.3814, 1.7424),  # 1
        (23.6918, 0.8791, None),
        (50.2199, 2.5116, 1.66755),
        (-18.4561, 0.3139, None),
        (-14.2511, 1.2558, 1.80384),  # 5
        (15.5302, 3.1395, 1.57501),
        (-16.1968, 1.8837, None),
        (82.7337, 3.3907, 1.5186),
        (-11.6146, 1.507, None),
        (0.0, d10, None),  # 10
        (-64.122, 3.3907, 1.7424),
        (-56.3781, 6.6557, None),
        (-9.769, 1.2558, 1.67003),
        (-33.3507, d14, None),  # 14
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
