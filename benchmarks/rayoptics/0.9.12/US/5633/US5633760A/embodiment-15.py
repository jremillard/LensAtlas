"""Zoom lens, 7 elements, 28.381 to 54.875 mm, f/4 to 7.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (10.8869, 6.72627),
    2: (6.1007, 19.240784),
    3: (3.0198, 34.816265),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-401.9, 6.736e-06, 5.173e-08, -8.493e-10, 1.111e-11),
    2: (10.64, 5.483e-05, 1.729e-07, -4.906e-09, 8.36e-11),
    11: (-7.775, 4.204e-05, 2.786e-07, -2.928e-10, 3.002e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-200.393, 1.507, 1.7424),  # 1
        (25.2981, 1.8837, None),
        (32.5403, 2.386, 1.66755),
        (-21.6035, 0.3767, None),
        (-15.1449, 1.2558, 1.80384),  # 5
        (14.7519, 4.1441, 1.57501),
        (-17.8386, 0.1256, None),
        (62.53, 4.3953, 1.5186),
        (-12.946, 1.507, None),
        (0.0, d10, None),  # 10
        (-59.0741, 4.3953, 1.7424),
        (-45.843, 5.9023, None),
        (-9.9459, 1.2558, 1.67003),
        (-38.1003, d14, None),  # 14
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
