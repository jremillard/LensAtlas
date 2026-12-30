"""Catadioptric lithography lens for 366 nm, 4 times smaller, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.5  # nm
STOP = 25
EPD = 1.0  # no value depends on it
DISTANCE = 59.296  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    25: (0.0, -1.27285e-09, -1.92865e-14, 6.21813e-19, -6.80975e-23, 6.04233e-27, 3.64479e-32),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-620.7809, 20.2974, 1.66611),  # 1
    (361.8305, 2.6174, None),
    (515.7935, 39.8858, 1.66611),
    (-455.1015, 14.7197, None),
    (431.3189, 36.9329, 1.53565),  # 5
    (-239.4002, 0.5, None),
    (-259.6013, 26.3534, 1.66611),
    (685.3286, 1.4303, None),
    (361.5709, 23.3934, 1.58001),
    (-1853.2955, 131.8538, None),  # 10
    (0.0, -77.8469, "mirror"),
    (-429.295, -32.3086, 1.55946),
    (455.4247, -27.6206, None),
    (401.0363, -12.0, 1.53565),
    (-180.0031, -5.6227, None),  # 15
    (-258.4722, -26.1321, 1.63583),
    (1301.3764, -2.0, None),
    (-1282.8931, -12.0, 1.53565),
    (-180.2226, -19.7282, None),
    (0.0, -91.7349, 1.47447),  # 20
    (0.0, 91.7349, "mirror"),
    (0.0, 2.0, None),
    (0.0, 6.0, 1.47447),
    (0.0, 18.2715, None),
    (-342.8790871187, -18.2715, "mirror"),  # 25
    (0.0, -6.0, 1.47447),
    (0.0, -2.0, None),
    (0.0, -91.7349, 1.47447),
    (0.0, -70.0, 1.47447),
    (0.0, -2.0, None),  # 30
    (0.0, -4.5, 1.47447),
    (0.0, -0.5, None),
    (-119.8912, -18.6508, 1.62732),
    (-610.684, -0.5, None),
    (-114.1327, -21.1139, 1.53565),  # 35
    (384.9135, -13.0576, 1.602),
    (-70.2077, -2.8552, None),
    (-85.7858, -16.9147, 1.62732),
    (-400.324, -0.818, None),
    (-151.5235, -19.581, 1.62732),  # 40
    (-54.0114, -6.3947, 1.55946),
    (-2011.1057, -4.0, None),  # 42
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
