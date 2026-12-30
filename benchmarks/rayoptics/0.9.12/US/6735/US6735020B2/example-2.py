"""Zoom lens, 7 elements, 4 to 10 mm, f/2.8 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.2  # no value depends on it

POSITIONS = {  # d6, d13, d15, d16
    1: (13.14, 2.21, 3.36, 3.62839),
    2: (4.71, 5.05, 4.36, 3.625156),
    3: (1.55, 8.03, 5.21, 3.620862),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12
    2: (0.0, 0.0179936, -0.000561701, 1.61551e-05, -2.24582e-06, 7.63002e-08, -2.1244e-09),
    8: (-0.109795, 0.0, -0.000455203, -8.60311e-06, 8.42391e-07, -8.03342e-08, 0.0),
    14: (0.0, 0.0, -0.000601215, 8.90015e-06, 7.03373e-07, -1.99661e-07, 4.55392e-09),
}  # fmt: skip


def rows(d6, d13, d15, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (20.882, 1.0, 1.49171),  # 1
        (5.405, 2.52, None),
        (51.498, 0.6, 1.804),
        (7.206, 1.04, None),
        (9.932, 2.0, 1.84666),  # 5
        (46.317, d6, None),
        (0.0, 0.0, None),
        (4.712, 1.8, 1.49171),
        (-10.725, 0.32, None),
        (-8.83, 1.4, 1.58306),  # 10
        (5.043, 0.43, None),
        (8.709, 1.6, 1.6968),
        (-13.026, d13, None),
        (19.91, 1.5, 1.49171),
        (-302.095, d15, None),  # 15
        (0.0, d16, None),  # 16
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
                coefs=[*terms],  # starts with r^2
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
