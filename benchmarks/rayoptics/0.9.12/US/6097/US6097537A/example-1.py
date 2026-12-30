"""Lithography lens with a concave mirror and an off-axis slit for 193 nm, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 53
EPD = 1.0  # no value depends on it
DISTANCE = 136.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    43: (0.0, -4.46592e-09, -4.53957e-15, -2.05385e-19, -4.85866e-24),
    55: (0.0, 1.30299e-08, 1.08307e-13, 1.07069e-18, 1.32127e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -121.622282, "mirror"),  # 1
    (-1967.58802, -36.3, 1.56033),
    (461.23833, -0.10692, None),
    (-264.03622, -44.0, 1.56033),
    (-1512.13989, -131.494209, None),  # 5
    (1221.82968, -29.7, 1.56033),
    (-25338.03804, -0.299345, None),
    (-664.00557, -27.5, 1.56033),
    (-148.84974, -24.814835, None),
    (-251.86051, -49.5, 1.56033),  # 10
    (360.39841, -0.1, None),
    (482.78552, -18.7, 1.56033),
    (-281.19596, -5.034093, None),
    (-563.37964, -27.5, 1.56033),
    (-2045.99337, -20.46, None),  # 15
    (235.10356, -18.7, 1.56033),
    (-4300.32289, -1.59426, None),
    (-426.84111, -27.5, 1.56033),
    (4351.96037, -13.911919, None),
    (209.48701, -19.8, 1.56033),  # 20
    (296.68194, -31.698975, None),
    (328.68841, 31.698975, "mirror"),
    (296.68194, 19.8, 1.56033),
    (209.48701, 13.911919, None),
    (4351.96037, 27.5, 1.56033),  # 25
    (-426.84111, 1.59426, None),
    (-4300.32289, 18.7, 1.56033),
    (235.10356, 20.46, None),
    (-2045.99337, 27.5, 1.56033),
    (-563.37964, 5.034093, None),  # 30
    (-281.19596, 18.7, 1.56033),
    (482.78552, 0.1, None),
    (360.39841, 49.5, 1.56033),
    (-251.86051, 24.814835, None),
    (-148.84974, 27.5, 1.56033),  # 35
    (-664.00557, 0.299345, None),
    (-25338.03804, 29.7, 1.56033),
    (1221.82968, 131.494209, None),
    (-1512.13989, 44.0, 1.56033),
    (-264.03622, 0.10692, None),  # 40
    (461.23833, 36.3, 1.56033),
    (-1967.58802, 414.335315, None),
    (6876.44925, 44.0, 1.56033),
    (-488.24425, 98.273364, None),
    (949.54747, 23.1, 1.56033),  # 45
    (380.0, 10.438319, None),
    (824.6083, 49.5, 1.56033),
    (-11352.29016, 254.550884, None),
    (-51712.00506, 26.4, 1.56033),
    (310.24257, 6.440918, None),  # 50
    (378.70003, 61.6, 1.56033),
    (-835.09235, 86.082771, None),
    (0.0, 37.011572, None),
    (312.99786, 27.5, 1.56033),
    (317.35784, 4.76103, None),  # 55
    (265.14846, 49.5, 1.56033),
    (-2270.69764, 15.548079, None),
    (231.99665, 60.5, 1.56033),
    (-14822.69804, 67.603735, None),
    (143.66448, 36.3, 1.56033),  # 60
    (827.0647, 10.206244, None),
    (-5784.09653, 13.2, 1.56033),
    (404.40593, 0.1, None),
    (185.03629, 49.5, 1.56033),
    (2867.73663, 6.0, None),  # 65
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
