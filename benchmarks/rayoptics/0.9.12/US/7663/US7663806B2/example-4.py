"""Projection lens, 16 elements, focal length 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.2, 0.006553, 0.003999, -0.0007848, 2.532e-06, 1.285e-05, -8.092e-07, -6.847e-08, 4.364e-09, 6.097e-10, -4.396e-11),
    2: (-3.798, 0.005776, 0.003456, -0.0006593, 8.928e-06, 2.352e-06, -1.733e-07, 4.866e-08, -4.797e-11, -7.716e-10, 4.272e-11),
    20: (0.0, 0.0, -0.0064, 0.007957, -0.001635, -0.003244, 0.003729, -0.001867, 0.0004019, 0.0, 0.0),
    21: (0.0, 0.0, -0.003432, 0.01097, -0.007769, 0.0008899, 0.002803, -0.002141, 0.0004976, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-11.029, 1.081, 1.491),  # 1
    (215.476, 1.713, None),
    (8.717, 0.463, 1.713),
    (4.576, 1.484, None),
    (6.693, 0.463, 1.773),  # 5
    (2.913, 1.303, None),
    (-35.88, 0.386, 1.805),
    (3.675, 2.619, None),
    (9.82, 0.926, 1.773),
    (3.316, 1.405, 1.699),  # 10
    (-21.61, 1.467, None),
    (0.0, 0.0, None),
    (5.857, 0.939, 1.847),
    (-9.096, 0.022, None),
    (-7.959, 0.772, 1.834),  # 15
    (2.265, 0.903, 1.532),
    (18.476, 0.046, None),
    (4.729, 1.121, 1.487),
    (-4.448, 0.062, None),
    (-7.615, 0.463, 1.51),  # 20
    (-11.452, 0.046, None),
    (27.975, 0.193, 1.773),
    (3.155, 1.479, 1.497),
    (-4.903, 0.046, None),
    (-11.73, 0.201, 1.805),  # 25
    (4.566, 1.291, 1.497),
    (-6.325, 0.046, None),
    (7.147, 1.275, 1.497),
    (-5.961, 1.402, None),
    (0.0, 3.86, 1.517),  # 30
    (0.0, 0.004094911, None),  # 31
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
