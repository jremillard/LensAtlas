"""Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 23
EPD = 1.0  # no value depends on it
DISTANCE = 63.3853  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    23: (0.0, 6.08975e-11, 2.64378e-14, 9.82237e-19, 7.98056e-23, -5.96805e-27, 4.85179e-31),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-158.7745, 15.0, 1.50833),  # 1
    (-177.888, 36.113, None),
    (-556.6911, 22.2126, 1.50833),
    (-202.0072, 38.7188, None),
    (-183.7199, 15.0, 1.50833),  # 5
    (-558.8803, 10.0674, None),
    (427.2527, 28.801, 1.50833),
    (-612.245, 132.332, None),
    (0.0, -74.0, "mirror"),
    (-240.481, -33.3135, 1.50833),  # 10
    (2050.9592, -29.3434, None),
    (421.7829, -12.0, 1.50833),
    (-145.6176, -4.2326, None),
    (-150.4759, -46.5091, 1.50833),
    (472.0653, -2.0, None),  # 15
    (-1472.279, -15.0, 1.50833),
    (-138.2223, -27.206, None),
    (0.0, -91.8186, 1.50833),
    (0.0, 91.8186, "mirror"),
    (0.0, 2.0, None),  # 20
    (0.0, 6.0, 1.50833),
    (0.0, 17.9918, None),
    (-345.9597095322, -17.9918, "mirror"),
    (0.0, -6.0, 1.50833),
    (0.0, -2.0, None),  # 25
    (0.0, -91.8186, 1.50833),
    (0.0, -70.0, 1.50833),
    (0.0, -2.0, None),
    (0.0, -4.5, 1.50833),
    (0.0, -0.75, None),  # 30
    (-175.133, -17.7754, 1.50833),
    (1737.4442, -0.75, None),
    (-108.8178, -18.2407, 1.50833),
    (-580.137, -0.75, None),
    (-202.2637, -31.1216, 1.50833),  # 35
    (-86.6025, -2.3507, None),
    (-122.1235, -17.9476, 1.50833),
    (-488.7122, -0.2, None),
    (-160.8506, -6.15, 1.50833),
    (-360.1907, -4.0, None),  # 40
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
