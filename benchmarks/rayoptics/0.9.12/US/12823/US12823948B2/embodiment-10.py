"""Camera lens, 6 elements, 16.57 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-9.02, 0.00268, -0.000497, 0.000125, -2.04e-05, 2.19e-06, -1.52e-07, 6.7e-09, -1.7e-10, 1.9e-12),
    3: (4.77, 0.00146, -0.000671, 0.00021, -4.07e-05, 5.17e-06, -4.32e-07, 2.31e-08, -7.16e-10, 9.78e-12),
    7: (0.801, -0.000852, 0.000453, -0.000678, 0.000386, -0.00013, 2.67e-05, -3.31e-06, 2.28e-07, -6.75e-09),
    8: (-0.0446, 0.00619, -0.00142, 0.0003, -8e-05, 2.25e-05, -4.82e-06, 6.57e-07, -5.02e-08, 1.6e-09),
    9: (3.49, -0.000354, 0.000195, 2.31e-05, -2.31e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-0.943, -0.0047, 0.00178, -0.000648, 0.000827, -0.000545, 0.0002, -4.18e-05, 4.63e-06, -2.11e-07),
    11: (-99.0, -0.00313, 1.26e-05, 0.000197, -5.08e-05, -3.82e-06, 5.34e-07, 6.98e-09, 1.09e-09, 2.67e-13),
    12: (81.7, 0.00421, -7.47e-05, -0.000156, -1.44e-05, 1.14e-06, 2e-07, -1.81e-08, 2.06e-11, -5.4e-11),
    13: (-68.8, 0.0058, 0.00185, -0.00186, 0.000492, -6.48e-05, 4.86e-06, -2.13e-07, 5.14e-09, -5.29e-11),
    14: (-1.87, 0.00637, 0.00241, -0.00326, 0.00131, -0.000302, 4.34e-05, -3.76e-06, 1.77e-07, -3.47e-09),
    15: (-1.53e-05, -0.00631, -0.000832, 0.00333, -0.00661, 0.00519, -0.00193, 0.000111, 0.000224, -0.000114),
    16: (-1.47, -0.0157, 0.00144, 0.000502, -0.00141, 0.000974, -0.000271, -1.95e-05, 4.09e-05, -1.51e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (9.186, 1.3, 1.536),
    (14.092, 1.15, None),
    (0.0, 3.2, 1.931),
    (0.0, 3.2, 1.931),  # 5
    (0.0, 3.3, None),
    (4.105, 1.959, 1.536),
    (-11.231, 0.101, None),
    (-11.368, 0.95, 1.619),
    (4.088, 1.535, None),  # 10
    (-47.723, 0.4, 1.546),
    (-28.349, 0.107, None),
    (-18.19, 1.07, 1.667),
    (-4.121, 0.74, None),
    (-37.392, 0.66, 1.644),  # 15
    (6.837, 4.233, None),
    (0.0, 0.21, 1.518),
    (0.0, 1.145, None),  # 18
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
