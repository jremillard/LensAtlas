"""Lithography lens with two mirrors, 157 nm, NA 0.75, table 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.6  # nm
STOP = 53
EPD = 1.0  # no value depends on it
DISTANCE = 50.91283  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.14199e-08, 1.01382e-12, -5.0722e-18, 4.10909e-21),
    6: (0.0, -3.55346e-08, 2.93775e-12, 5.14678e-18, 1.70581e-20),
    10: (0.0, -1.37576e-07, -4.30519e-11, 9.94337e-15, -4.68002e-18),
    17: (0.0, -1.44554e-07, 1.06034e-11, -9.46352e-16, 9.59437e-21),
    24: (0.0, 2.23492e-07, 3.83833e-12, -1.9422e-15, 1.06429e-18),
    27: (0.0, -1.61976e-08, -5.84652e-13, -1.93271e-17, -6.50552e-22),
    28: (0.0, 1.32322e-08, 6.73254e-13, 2.56289e-17, 4.13237e-22),
    32: (0.0, 1.32322e-08, 6.73254e-13, 2.56289e-17, 4.13237e-22),
    33: (0.0, -1.61976e-08, -5.84652e-13, -1.93271e-17, -6.50552e-22),
    37: (0.0, -1.61976e-08, -5.84652e-13, -1.93271e-17, -6.50552e-22),
    38: (0.0, 1.32322e-08, 6.73254e-13, 2.56289e-17, 4.13237e-22),
    41: (0.0, -2.41471e-07, -1.897e-11, 1.50133e-15, -6.00549e-19),
    45: (0.0, -5.02983e-08, 3.6301e-12, -1.33698e-17, -2.78297e-21),
    52: (0.0, 2.62291e-08, 1.74496e-12, 7.26166e-17, -1.25632e-21),
    57: (0.0, 1.18587e-08, -2.20599e-12, 9.04169e-17, -8.14939e-21),
    60: (0.0, -1.82017e-08, -8.84609e-12, 7.15263e-16, -1.61609e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3000.0, 20.77738, 1.56),  # 1
    (-187.1556, 92.40346, None),
    (-558.99669, 25.971725, 1.56),
    (-210.93675, 15.861605, None),
    (263.61227, 25.971725, 1.56),  # 5
    (1257.9073, 13.379506, None),
    (150.0, 29.526565, 1.56),
    (94.28503, 30.499818, None),
    (420.59234, 20.8, 1.56),
    (141.55197, 13.169057, None),  # 10
    (522.48173, 20.722934, 1.56),
    (155.53167, 6.108278, None),
    (1055.46476, 17.35912, 1.56),
    (-130.14083, 22.492621, None),
    (671.87155, 21.568896, 1.56),  # 15
    (-160.0, 37.130352, None),
    (-225.56184, 20.67795, 1.56),
    (-101.07298, 14.929386, None),
    (156.60829, 20.0, 1.56),
    (241.09685, 3.949536, None),  # 20
    (191.75976, 20.77738, 1.56),
    (480.1799, 3.469721, None),
    (127.28576, 33.411885, 1.56),
    (-1587.54253, 29.129562, None),
    (238.26996, 35.886388, None),  # 25
    (376.45128, 25.60916, 1.56),
    (150.58157, 97.992889, None),
    (-194.22167, 25.60916, 1.56),
    (-1120.36909, 31.786896, None),
    (-246.29797, -31.786896, "mirror"),  # 30
    (-1120.36909, -25.60916, 1.56),
    (-194.22167, -97.992889, None),
    (150.58157, -25.60916, 1.56),
    (376.45128, -35.886388, None),
    (238.26996, 35.886388, "mirror"),  # 35
    (376.45128, 25.60916, 1.56),
    (150.58157, 97.992889, None),
    (-194.22167, 25.60916, 1.56),
    (-1120.36909, 31.786896, None),
    (-246.29797, 31.010448, None),  # 40
    (-3000.0, 43.702739, 1.56),
    (-126.02993, 5.832116, None),
    (-506.82326, 18.699642, 1.56),
    (619.13207, 26.763769, None),
    (-1377.0022, 44.048046, 1.56),  # 45
    (-126.12121, 5.581666, None),
    (-3000.0, 31.16607, 1.56),
    (-211.50805, 101.102525, None),
    (-404.56272, 18.699642, 1.56),
    (3000.0, 18.0, None),  # 50
    (321.09183, 25.0, 1.56),
    (3000.0, 31.2, None),
    (0.0, 32.963838, None),
    (179.49045, 30.535668, 1.56),
    (3000.0, 42.026705, None),  # 55
    (228.90738, 20.198128, 1.56),
    (3000.0, 1.123733, None),
    (100.73952, 33.183232, 1.56),
    (1100.0, 6.964116, None),
    (-2754.4302, 15.0, 1.56),  # 60
    (493.2139, 6.009195, None),
    (164.38322, 40.068312, 1.56),
    (2793.72651, 13.234625, None),  # 63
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
