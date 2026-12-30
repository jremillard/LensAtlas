"""Lithography lens with two mirrors on one axis for 157 nm, 4 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.0  # nm
STOP = 25
EPD = 1.0  # no value depends on it
DISTANCE = 50.962  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 4.57538e-08, 7.817822e-13, -5.883907e-16, 1.371733e-19, -1.760415e-23, 8.84023e-28),
    3: (0.0, 1.832675e-08, -2.154592e-13, -1.520651e-16, -8.218511e-21, 6.179683e-25, 8.769913e-28),
    5: (0.8415167, 1.15513e-08, 1.103292e-13, -1.409211e-17, -1.720226e-21, -5.814168e-26, 4.284447e-29),
    7: (0.0, 1.832675e-08, -2.154592e-13, -1.520651e-16, -8.218511e-21, 6.179683e-25, 8.769913e-28),
    8: (0.0, 2.539857e-09, 6.897518e-13, -2.70667e-16, 2.977375e-20, -1.502713e-24, 2.475219e-29),
    10: (0.65259, -3.453255e-10, 6.892838e-13, -1.705759e-16, 1.444644e-20, -1.403417e-25, -3.42282e-29),
    12: (0.0, 2.539857e-09, 6.897518e-13, -2.70667e-16, 2.977375e-20, -1.502713e-24, 2.475219e-29),
    14: (0.0, -2.178001e-09, 4.103517e-13, -1.817801e-17, 5.715837e-22, -1.027112e-26, 8.042716e-32),
    15: (0.0, 4.46348e-09, 3.163776e-14, 7.085203e-19, 0.0, 3.066558e-28, 0.0),
    17: (0.0, -1.282492e-08, 3.641378e-13, -2.566752e-17, 6.095086e-22, -8.993226e-27, -1.018383e-31),
    20: (0.0, 2.691714e-08, 3.794681e-12, 1.766293e-16, -1.533138e-20, 6.283744e-24, -5.389611e-28),
    21: (0.0, -2.046926e-07, 8.688717e-12, 4.769864e-16, -8.554569e-20, 5.836557e-24, -1.386454e-27),
    24: (0.0, 1.946135e-08, 5.791056e-12, -3.912959e-16, 4.417233e-20, -3.35901e-24, 9.801933e-29),
    26: (0.0, 2.141413e-09, -8.073433e-13, -6.990201e-16, 6.444734e-20, -3.453019e-24, 7.077619e-29),
    29: (0.0, -2.143697e-08, 3.327692e-11, -5.094587e-15, 1.783172e-18, -4.057529e-22, 2.496099e-26),
    30: (0.0, -2.020052e-07, -8.522637e-12, -7.090867e-15, 1.840499e-18, -1.434596e-21, -8.941485e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (549.485, 18.225, 1.56),  # 1
    (-348.358, 404.377, None),
    (-117.591, 15.0, 1.56),
    (-11246.509, 21.694, None),
    (-181.192, -21.694, "mirror"),  # 5
    (-11246.509, -15.0, 1.56),
    (-117.591, -352.697, None),
    (-2026.523, -18.862, 1.56),
    (461.05, -4.621, None),
    (-376.405, 4.621, "mirror"),  # 10
    (461.05, 18.862, 1.56),
    (-2026.523, 398.89, None),
    (1172.423, 42.79, 1.56),
    (-501.353, 0.404, None),
    (315.855, 47.177, 1.56),  # 15
    (1252.99, 3.907, None),
    (200.947, 27.2, 1.56),
    (240.64, 296.917, None),
    (-192.453, 10.0, 1.56),
    (602.106, 179.501, None),  # 20
    (-186.356, 10.0, 1.56),
    (438.885, 32.245, None),
    (541.516, 30.056, 1.56),
    (-149.805, 8.704, None),
    (0.0, 45.181, None),  # 25
    (179.275, 33.86, 1.56),
    (-370.567, 9.275, None),
    (94.992, 43.811, 1.56),
    (81.799, 18.12, None),
    (68.314, 41.095, 1.56),  # 30
    (-681.697, 30.0, None),  # 31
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
