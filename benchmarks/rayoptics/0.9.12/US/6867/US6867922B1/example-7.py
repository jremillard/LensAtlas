"""Lithography lens for 248 nm, NA 0.65, 4 times smaller, example 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 34
EPD = 1.0  # no value depends on it
DISTANCE = 93.869  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    10: (-0.2717797, -2.885201e-08, -6.026619e-13, -2.918385e-15, 1.725616e-18, -5.375995e-22, 7.517989e-26),
    11: (1.419563, -1.16749e-08, 4.04558e-12, -3.781544e-15, 2.436852e-18, -8.052113e-22, 1.108873e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (685.809, 16.517, 1.5085),  # 1
    (-441.006, 0.1, None),
    (397.311, 18.226, 1.5085),
    (-571.011, 0.138, None),
    (266.971, 21.856, 1.5085),  # 5
    (-5608.095, 11.732, None),
    (305.5587, 27.236, 1.5085),
    (99.728, 17.46, None),
    (114008.101, 14.287, 1.5085),
    (111.532, 24.508, None),  # 10
    (-203.639, 11.0, 1.5085),
    (262.585, 19.913, None),
    (-149.765, 11.0, 1.5085),
    (-603.441, 12.966, None),
    (-250.839, 15.788, 1.5085),  # 15
    (-170.46, 2.11, None),
    (2105.855, 28.463, 1.5085),
    (-226.097, 3.907, None),
    (1676.122, 25.733, 1.5085),
    (-328.306, 0.1, None),  # 20
    (576.425, 26.582, 1.5085),
    (-512.315, 3.154, None),
    (215.803, 31.871, 1.5085),
    (-4089.312, 0.294, None),
    (243.97, 33.267, 1.5085),  # 25
    (143.075, 8.148, None),
    (196.795, 11.8, 1.5085),
    (139.205, 30.93, None),
    (-219.681, 11.8, 1.5085),
    (211.178, 32.392, None),  # 30
    (-136.079, 11.8, 1.5085),
    (1362.342, 39.669, None),
    (-486.992, 20.686, 1.5085),
    (-227.41, 44.612, None),
    (13247.358, 34.699, 1.5085),  # 35
    (-270.597, 0.1, None),
    (790.036, 26.195, 1.5085),
    (-869.446, 0.1, None),
    (518.02, 33.193, 1.5085),
    (-790.408, 16.284, None),  # 40
    (-327.775, 25.0, 1.5085),
    (-444.896, 0.1, None),
    (266.574, 36.001, 1.5085),
    (5487.547, 0.1, None),
    (147.257, 35.23, 1.5085),  # 45
    (313.243, 0.1, None),
    (140.928, 22.653, 1.5085),
    (215.247, 10.541, None),
    (430.568, 11.0, 1.5085),
    (84.708, 26.961, None),  # 50
    (93.991, 25.87, 1.5085),
    (862.356, 9.5, None),
    (-991.884, 24.29, 1.5085),
    (-731.263, 28.169, None),  # 54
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
