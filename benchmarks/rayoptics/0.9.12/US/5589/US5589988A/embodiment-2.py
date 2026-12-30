"""Camera lens, 8 elements, 35.7 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d15
    1: (7.2, 4.95, 38.0),
    2: (1.12, 3.61, 44.496346),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.40565, -1.088217e-05, 1.722685e-08, -6.285167e-11, 1.329922e-13),
}  # fmt: skip


def rows(d5, d8, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (121.55, 2.0, 1.7481),  # 1
        (32.394, 10.3, None),
        (-112.132, 16.0, 1.51454),
        (40.278, 8.0, 1.84042),
        (-111.346, d5, None),  # 5
        (39.83, 9.0, 1.84042),
        (-100.255, 3.29, 1.7552),
        (72.445, d8, None),
        (0.0, 8.3, None),
        (-30.564, 1.4, 1.86074),  # 10
        (138.064, 1.3, None),
        (330.741, 10.6, 1.80411),
        (-39.363, 0.35, None),
        (-454.597, 4.8, 1.80411),
        (-41.961, d15, None),  # 15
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
print(json.dumps(out))
