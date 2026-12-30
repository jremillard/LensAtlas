"""Lithography lens with a concave mirror for 157 nm, NA 0.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.624  # nm
STOP = 42
EPD = 1.0  # no value depends on it
DISTANCE = 180.6367  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -6.00493e-08, 5.77252e-13, 1.82616e-18, -4.73328e-22, 5.51714e-27, 5.08985e-32),
    8: (0.0, -2.0324e-07, -2.35744e-12, 2.48815e-15, -3.92416e-20, -3.37603e-23, 3.13488e-27),
    18: (0.0, 1.02293e-08, -3.1332e-14, 7.13401e-18, -1.6442e-21, 3.02692e-25, -2.1846e-29),
    20: (0.0, -1.78974e-08, -3.14469e-13, -1.08289e-17, 1.61279e-22, -3.64258e-26, 2.91534e-30),
    28: (0.0, -1.78974e-08, -3.14469e-13, -1.08289e-17, 1.61279e-22, -3.64258e-26, 2.91534e-30),
    36: (0.0, -2.10087e-08, -4.273e-14, 7.03324e-18, -8.90549e-23, -5.62876e-26, 3.85251e-30),
    38: (0.0, 2.53912e-08, 3.91063e-13, 7.05067e-18, 2.97494e-22, -1.09989e-26, 3.64199e-31),
    41: (0.0, -1.15678e-08, -1.04478e-13, -1.72165e-18, 3.51511e-22, -2.28722e-27, 1.43968e-31),
    52: (0.0, -3.26364e-08, -5.39112e-13, 4.63415e-17, -6.39744e-21, 2.45549e-25, -5.36486e-30),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (338.1128, 43.1828, 1.5593067),  # 1
    (-344.9356, 1.0, None),
    (-599.9988, 18.0, 1.5593067),
    (-750.0, 3.8448, None),
    (-3025.0, 33.661, 1.5593067),  # 5
    (-248.3324, 52.8928, None),
    (123.3512, 50.0, 1.5593067),
    (137.9069, 94.2897, None),
    (-79.1554, 50.0, 1.5593067),
    (-622.2967, 11.3371, None),  # 10
    (-184.1414, 33.8374, 1.5593067),
    (-113.4803, 14.3635, None),
    (-449.4836, 38.4631, 1.5593067),
    (-145.4454, 1.0, None),
    (990.395, 35.4539, 1.5593067),  # 15
    (-266.8459, 13.1001, None),
    (230.4657, 43.1276, 1.5593067),
    (905.8792, 86.0, None),
    (0.0, -322.8159, "mirror"),
    (160.0, -20.0, 1.5593067),  # 20
    (1029.3354, -39.7098, None),
    (170.0, -27.0, 1.5593067),
    (335.4155, -25.7429, None),
    (211.5661, 25.7429, "mirror"),
    (335.4155, 27.0, 1.5593067),  # 25
    (170.0, 39.7098, None),
    (1029.3354, 20.0, 1.5593067),
    (160.0, 322.8159, None),
    (0.0, -109.1661, "mirror"),
    (-2979.2971, -27.9776, 1.5593067),  # 30
    (259.8472, -1.0, None),
    (-274.0559, -32.1994, 1.5593067),
    (788.0182, -1.0, None),
    (-226.6395, -40.0, 1.5593067),
    (-775.7225, -17.4073, None),  # 35
    (286.8379, -18.0, 1.5593067),
    (-220.3372, -218.216, None),
    (800.0, -25.0, 1.5593067),
    (369.0625, -55.3479, None),
    (-246.436, -31.1478, 1.5593067),  # 40
    (-707.1086, -33.8357, None),
    (0.0, -5.0, None),
    (-541.347, -46.1825, 1.5593067),
    (339.2085, -20.2043, None),
    (186.8545, -25.0, 1.5593067),  # 45
    (270.5486, -1.0, None),
    (0.0, -27.9903, 1.5593067),
    (513.9686, -1.0, None),
    (-361.1692, -33.626, 1.5593067),
    (3025.0, -1.0, None),  # 50
    (-154.7547, -37.2001, 1.5593067),
    (-576.9675, -1.0, None),
    (-139.4272, -33.3665, 1.5593067),
    (-736.4201, -3.6217, None),
    (-1640.0282, -32.3202, 1.5593067),  # 55
    (0.0, -17.0, None),  # 56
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
