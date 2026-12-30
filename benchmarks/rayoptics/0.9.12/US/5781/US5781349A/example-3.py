"""Projection lens, 14 elements, 141.96 to 173.19 mm, f/4 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d29, d30
    1: (68.12, 0.0, 352.8234),
    2: (55.62, 26.78, 352.8128),
    3: (45.37, 53.56, 352.8113),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (2.554, 7.65e-08, -2.919e-11, 9.951e-15, -7.035e-19, -1.578e-22),
    29: (-0.3734, 2.91e-08, -3.501e-12, 3.573e-15, -7.709e-19, 5.46e-23),
}  # fmt: skip


def rows(d12, d29, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (201.69, 6.8, 1.62299),  # 1
        (79.92, 15.24, None),
        (171.74, 14.53, 1.51633),
        (-934.47, 0.4, None),
        (126.47, 5.1, 1.60311),  # 5
        (62.81, 49.35, None),
        (83.12, 3.6, 1.7725),
        (66.06, 14.23, None),
        (-90.81, 3.5, 1.7725),
        (827.34, 0.2, None),  # 10
        (166.18, 9.76, 1.6727),
        (-156.38, d12, None),
        (0.0, 1.0, None),
        (765.37, 9.72, 1.51823),
        (-161.69, 9.37, None),  # 15
        (-84.25, 4.4, 1.7725),
        (-125.28, 13.05, None),
        (249.53, 13.53, 1.51823),
        (-165.04, 37.33, None),
        (-194.33, 4.6, 1.7725),  # 20
        (162.9, 2.57, None),
        (156.16, 14.04, 1.497),
        (-189.05, 0.2, None),
        (-3750.64, 4.7, 1.834),
        (220.84, 1.07, None),  # 25
        (275.71, 11.76, 1.497),
        (-200.72, 0.2, None),
        (-1000.88, 10.31, 1.48749),
        (-150.0, d29, None),
        (0.0, d30, None),  # 30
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
