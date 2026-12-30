"""Zoom lens, 15 elements, 22.5 to 214.94 mm, f/4.6 to 7.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d22, d25, d29
    1: (0.858, 14.126, 4.775, 4.047, 18.101553),
    2: (22.154, 6.354, 0.1, 4.835, 41.551732),
    3: (40.664, 0.631, 0.58, 3.318, 67.101554),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 6.63928e-06, -3.55615e-08, 2.89514e-10, -1.10335e-12, 5.48797e-15),
    21: (0.0, 5.90762e-05, 8.25729e-07, -1.2752e-08, -8.7916e-11, 1.50204e-12),
    22: (0.0, 0.000192234, 4.38661e-07, 5.98185e-08, -1.65655e-09, 1.57128e-11),
    26: (0.0, -0.000105538, -1.09109e-06, 4.35034e-08, -8.2295e-10, 4.04134e-12),
    27: (0.0, -6.99478e-05, -8.78854e-07, 2.99047e-08, -5.03612e-10, 2.08829e-12),
}  # fmt: skip


def rows(d5, d15, d22, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (62.115, 0.85, 1.8335),  # 1
        (49.652, 6.692, 1.4931),
        (1351.225, 0.1, None),
        (44.8, 4.254, 1.4931),
        (96.785, d5, None),  # 5
        (35.557, 0.85, 1.7725),
        (12.555, 5.826, None),
        (-38.037, 0.85, 1.7725),
        (53.529, 0.1, None),
        (24.577, 2.601, 1.8335),  # 10
        (-208.564, 2.468, None),
        (-18.453, 0.85, 1.7545),
        (-1321.161, 0.1, None),
        (39.994, 1.004, 1.7725),
        (51.421, d15, None),  # 15
        (0.0, 0.1, None),
        (14.027, 3.681, 1.4931),
        (-550.07, 0.1, None),
        (12.779, 4.5, 1.4931),
        (-56.499, 0.867, None),  # 20
        (-32.009, 2.058, 1.834),
        (49.01, d22, None),
        (27.407, 2.594, 1.48749),
        (-43.211, 2.579, 1.8335),
        (-89.26, d25, None),  # 25
        (-27.032, 2.611, 1.84666),
        (-16.154, 1.161, None),
        (-11.853, 0.85, 1.7545),
        (-38.069, d29, None),  # 29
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
