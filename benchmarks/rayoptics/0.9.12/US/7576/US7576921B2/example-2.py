"""Zoom projection lens, 13 elements, 21.83 to 32.07 mm, f/1.85 to 2.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d10, d12, d15, d23, d29
    1: (3.9, 12.88, 37.0, 18.79, 1.92, 0.78, 4.961017),
    2: (3.9, 5.12, 32.7, 16.74, 7.99, 8.81, 4.987063),
    3: (3.9, 1.37, 19.04, 19.89, 10.16, 20.9, 5.020524),
    4: (4.21, 12.58, 37.0, 18.79, 1.92, 0.78, 4.953068),
    5: (3.59, 13.19, 37.0, 18.79, 1.92, 0.78, 4.955194),
    6: (4.21, 1.07, 19.04, 19.89, 10.16, 20.9, 5.003491),
    7: (3.59, 1.68, 19.04, 19.89, 10.16, 20.9, 5.008046),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 3.603e-05, -1.196e-07, 3.811e-10, -6.816e-13, 5.882e-16),
    4: (-0.321, 3.171e-05, -1.32e-07, 3.605e-10, -5.625e-13, 1.194e-16),
    13: (0.0, -4.233e-06, 4.57e-09, 2.119e-11, 1.685e-13, 1.603e-16),
    14: (0.0, -1.962e-06, 8.354e-09, -3.922e-12, 3.91e-13, -4.491e-16),
}  # fmt: skip


def rows(d6, d8, d10, d12, d15, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (32.398, 3.0, 1.805),  # 1
        (20.568, 7.43, None),
        (182.576, 3.6, 1.529),
        (31.944, 11.17, None),
        (-23.895, 2.0, 1.487),  # 5
        (-88.669, d6, None),
        (-38.717, 4.03, 1.834),
        (-30.96, d8, None),
        (116.756, 3.9, 1.834),
        (-184.486, d10, None),  # 10
        (42.683, 4.65, 1.567),
        (-2453.112, d12, None),
        (-158.031, 2.53, 1.583),
        (-62.096, 1.44, None),
        (0.0, d15, None),  # 15
        (-66.083, 1.1, 1.834),
        (24.33, 6.7, 1.487),
        (-25.658, 1.71, None),
        (-20.756, 1.4, 1.806),
        (74.326, 6.24, 1.487),  # 20
        (-34.883, 0.5, None),
        (161.145, 9.18, 1.496),
        (-27.972, d23, None),
        (75.477, 4.14, 1.805),
        (-1016.39, 1.5, None),  # 25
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
