"""Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 414.498  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 3.95493e-13, 1.68923e-17, 3.38178e-23, 1.34005e-27),
    20: (0.0, -3.4099e-11, -1.16056e-16, -2.45212e-22, -2.60273e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8211.322, 38.636, 1.508385),  # 1
    (-439.506, 0.1, None),
    (239.531, 74.172, 1.508385),
    (1059.356, 0.1, None),
    (220.874, 71.349, 1.508385),  # 5
    (192.087, 28.244, None),
    (9114.936, 13.285, 1.508385),
    (135.907, 347.569, None),
    (-236.652, 19.683, 1.508385),
    (-287.731, 551.277, None),  # 10
    (-1024.933, -551.277, "mirror"),
    (-287.731, -19.683, 1.508385),
    (-236.652, -314.837, None),
    (-149.845, -31.308, 1.508385),
    (-137.269, -33.137, None),  # 15
    (257.207, -10.0, 1.508385),
    (-315.674, -37.792, None),
    (-459.634, -27.954, 1.508385),
    (431.125, -848.56, None),
    (1044.12, 752.496, "mirror"),  # 20
    (106.792, 12.0, 1.508385),
    (105.55, 24.044, None),
    (344.933, 16.641, 1.508385),
    (-1397.225, 0.1, None),
    (105.435, 30.284, 1.508385),  # 25
    (890.603, 8.066, None),
    (-297.345, 32.551, 1.508385),
    (-486.516, 1.643, None),
    (154.666, 44.945, 1.508385),
    (-706.316, 24.77, None),  # 30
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
