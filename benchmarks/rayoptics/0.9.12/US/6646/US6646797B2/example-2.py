"""Catadioptric lithography lens for 193.4 nm, 4 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 179.836818  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.254955, 2.88011e-09, 1.97315e-14, 3.06816e-18, 0.0),
    8: (-0.112951, -8.65512e-11, -6.71998e-16, -6.70423e-19, 0.0),
    9: (-0.925654, -4.54939e-10, -4.4529e-15, -3.76839e-20, 0.0),
    15: (0.05363, 8.69858e-10, 2.40907e-15, 2.29343e-19, 1.01423e-24),
    17: (-0.111428, 3.54531e-10, 3.76023e-16, 7.15525e-20, 0.0),
    19: (0.05363, 8.69858e-10, 2.40907e-15, 2.29343e-19, 1.01423e-24),
    25: (172.76878, -3.81884e-10, -8.59147e-14, 3.45931e-18, -6.28469e-23),
    27: (0.129701, 3.53753e-09, 1.54211e-13, 4.12201e-19, -5.83718e-23),
    30: (2095.961373, 1.73519e-07, -4.05184e-10, 4.75715e-13, -3.14679e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-10250.79431, 30.0, 1.501265),  # 1
    (-717.04267, 2.438719, None),
    (383.49011, 51.0, 1.569285),
    (-285.17312, 1.469515, None),
    (-280.61345, 18.0, 1.501265),  # 5
    (355.18016, 268.88908, None),
    (-2851.14242, 20.0, 1.501265),
    (511.8239, 272.939367, None),
    (-869.71671, 65.0, 1.501265),
    (-327.57872, 1.173164, None),  # 10
    (-1190.29881, 40.0, 1.501265),
    (-642.56168, 1.0, None),
    (0.0, 320.0, 1.501265),
    (0.0, 40.965577, None),
    (-347.83226, 20.0, 1.501265),  # 15
    (-800.36628, 20.432301, None),
    (-638.57219, -20.432301, "mirror"),
    (-800.36628, -20.0, 1.501265),
    (-347.83226, -40.965577, None),
    (0.0, -160.0, 1.501265),  # 20
    (0.0, 160.0, "mirror"),
    (0.0, 1.0, None),
    (250.00239, 37.0, 1.501265),
    (1835.59656, 6.0, None),
    (-5396.89224, 15.0, 1.569285),  # 25
    (1137.05237, 1.0, None),
    (268.20043, 30.0, 1.501265),
    (2667.15845, 1.0, None),
    (170.52979, 120.218554, 1.501265),
    (1480.11693, 10.000001, None),  # 30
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
