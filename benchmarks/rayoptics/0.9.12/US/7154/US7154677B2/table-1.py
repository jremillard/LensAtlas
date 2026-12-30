"""Lithography lens for 193 nm, NA 0.75, 1 aspheric surface. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.304  # nm
STOP = 44
EPD = 1.0  # no value depends on it
DISTANCE = 49.2885  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 6.1839643e-09, -1.1347761e-12, 3.2783915e-17, -2.2000186e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-143.20731, 6.0, 1.56028895),  # 1
    (599.77254, 7.637, 0.999712),
    (-3259.25331, 17.8056, 1.56028895),
    (-215.68976, 0.75, 0.999712),
    (6352.48088, 21.0301, 1.56028895),  # 5
    (-222.9776, 0.75, 0.999712),
    (375.05253, 22.116, 1.56028895),
    (-496.09705, 0.75, 0.999712),
    (191.46102, 26.2629, 1.56028895),
    (-1207.32624, 0.75, 0.999712),  # 10
    (180.94629, 15.5881, 1.56028895),
    (100.48825, 25.3787, 0.999712),
    (-3031.88082, 6.0, 1.56028895),
    (122.14071, 23.8679, 0.999712),
    (-295.91467, 9.3246, 1.56028895),  # 15
    (-187.69852, 0.75, 0.999712),
    (-199.96963, 6.0, 1.56028895),
    (184.23629, 33.9482, 0.999712),
    (-112.01095, 6.0, 1.56028895),
    (-684.63799, 12.5079, 0.999712),  # 20
    (-225.51622, 18.6069, 1.56028895),
    (-137.30628, 0.75, 0.999712),
    (5312.93388, 38.3345, 1.56028895),
    (-178.79712, 0.75, 0.999712),
    (344.71979, 39.8511, 1.56028895),  # 25
    (-397.29552, 0.75, 0.999712),
    (165.51327, 39.6778, 1.501436),
    (7755.0954, 0.75, 0.999712),
    (195.28524, 23.8921, 1.56028895),
    (119.99272, 32.273, 0.999712),  # 30
    (-452.93918, 6.0, 1.56028895),
    (287.33119, 20.782, 0.999712),
    (-218.82578, 6.0, 1.56028895),
    (166.44429, 40.5757, 0.999712),
    (-103.90786, 6.4932, 1.56028895),  # 35
    (5916.68891, 13.3336, 0.999712),
    (-344.93456, 19.8584, 1.501436),
    (-165.11801, 0.75, 0.999712),
    (-11871.72431, 38.5095, 1.501436),
    (-174.34079, 0.75, 0.999712),  # 40
    (586.98079, 31.6915, 1.501436),
    (-414.20537, 0.75, 0.999712),
    (0.0, 3.6849, 0.999712),
    (0.0, 0.0, 0.999712),
    (0.0, 1.2566, 0.999712),  # 45
    (284.64742, 45.767, 1.501436),
    (-414.78783, 17.9539, 0.999712),
    (-234.72451, 14.5097, 1.56028895),
    (-593.08647, 14.773, 0.999712),
    (-323.13567, 42.1874, 1.56028895),  # 50
    (-229.06128, 0.75, 0.999712),
    (180.27184, 31.4105, 1.56028895),
    (652.02194, 0.75, 0.999712),
    (143.20049, 28.2444, 1.56028895),
    (383.51531, 14.7177, 0.999712),  # 55
    (-2122.47818, 14.114, 1.56028895),
    (312.60012, 1.3119, 0.999712),
    (111.92162, 46.5147, 1.56028895),
    (53.69539, 2.2604, 0.999712),
    (51.14657, 27.3776, 1.501436),  # 60
    (492.53747, 3.7815, 0.999712),
    (0.0, 3.0, 1.56028895),
    (0.0, 12.0, None),  # 63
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
