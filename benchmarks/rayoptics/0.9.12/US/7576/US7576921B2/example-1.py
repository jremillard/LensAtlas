"""Zoom projection lens, 13 elements, 21.79 to 31.85 mm, f/1.85 to 2.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d10, d12, d15, d23, d29
    1: (2.0, 17.25, 27.18, 22.66, 1.74, 0.5, 5.065797),
    2: (2.0, 5.79, 26.08, 16.18, 11.65, 9.63, 5.111195),
    3: (2.0, 0.32, 16.49, 17.47, 14.9, 20.16, 5.178128),
    4: (2.2, 16.67, 27.18, 22.66, 1.74, 0.5, 5.06857),
    5: (1.8, 17.83, 27.18, 22.66, 1.74, 0.5, 5.055566),
    6: (2.2, -0.25, 16.49, 17.47, 14.9, 20.16, 5.174365),
    7: (1.8, 0.9, 16.49, 17.47, 14.9, 20.16, 5.156193),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.967e-05, -9.811e-08, 3.034e-10, -4.865e-13, 2.697e-16),
    4: (-1.279, 2.582e-05, -1.149e-07, 3.036e-10, -4.48e-13, -2.078e-16),
    13: (0.0, -3.879e-06, 5.625e-09, -4.265e-11, 6.893e-13, -1.596e-15),
    14: (0.0, -2.145e-06, 5.69e-09, -3.216e-11, 7.085e-13, -1.806e-15),
}  # fmt: skip


def rows(d6, d8, d10, d12, d15, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (39.281, 2.32, 1.805),  # 1
        (20.39, 6.31, None),
        (173.744, 3.6, 1.529),
        (30.994, 10.35, None),
        (-22.72, 1.9, 1.487),  # 5
        (590.397, d6, None),
        (431.325, 6.38, 1.612),
        (-35.434, d8, None),
        (152.532, 3.37, 1.834),
        (-170.845, d10, None),  # 10
        (40.304, 4.69, 1.516),
        (804.656, d12, None),
        (-137.453, 2.17, 1.583),
        (-67.225, 0.5, None),
        (0.0, d15, None),  # 15
        (-82.657, 1.1, 1.834),
        (22.6, 7.44, 1.496),
        (-24.365, 1.67, None),
        (-20.49, 1.4, 1.834),
        (47.51, 6.98, 1.622),  # 20
        (-39.76, 0.5, None),
        (114.757, 9.53, 1.487),
        (-28.901, d23, None),
        (79.636, 3.46, 1.805),
        (12542.577, 1.5, None),  # 25
        (0.0, 32.76, 1.516),
        (0.0, 5.0, None),
        (0.0, 21.0, 1.672),
        (0.0, d29, None),  # 29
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
