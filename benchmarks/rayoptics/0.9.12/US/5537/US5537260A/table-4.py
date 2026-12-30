"""Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 23
EPD = 1.0  # no value depends on it
DISTANCE = 63.3853  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, -4.32261e-10, 3.50228e-14, 7.13264e-19, 2.73587e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-183.5661, 17.0, 1.50833),  # 1
    (-215.7867, 46.6205, None),
    (-601.1535, 21.4839, 1.50833),
    (-230.9702, 68.8075, None),
    (-195.1255, 15.0, 1.50833),  # 5
    (-345.451, 3.0, None),
    (435.8058, 24.9351, 1.50833),
    (-1045.1785, 130.0, None),
    (0.0, -64.5, "mirror"),
    (-210.791, -43.1418, 1.50833),  # 10
    (380.1625, -15.8065, None),
    (300.1724, -12.0, 1.50833),
    (-123.4555, -3.8871, None),
    (-126.8951, -41.3263, 1.50833),
    (972.6391, -1.5, None),  # 15
    (-626.4905, -12.0, 1.50833),
    (-116.6456, -31.8384, None),
    (0.0, -74.0, 1.50833),
    (0.0, 74.0, "mirror"),
    (0.0, 2.0, None),  # 20
    (0.0, 6.0, 1.50833),
    (0.0, 14.4638, None),
    (-300.6488001106, -14.4638, "mirror"),
    (0.0, -6.0, 1.50833),
    (0.0, -2.0, None),  # 25
    (0.0, -74.0, 1.50833),
    (0.0, -61.0, 1.50833),
    (0.0, -2.0, None),
    (0.0, -4.5, 1.50833),
    (0.0, -1.2, None),  # 30
    (-157.8776, -13.7501, 1.50833),
    (2282.2178, -1.2, None),
    (-94.0059, -13.485, 1.50833),
    (-466.6659, -1.2, None),
    (-147.2485, -22.2075, 1.50833),  # 35
    (-77.8924, -3.2091, None),
    (-159.288, -13.8321, 1.50833),
    (-519.485, -0.2, None),
    (-129.3683, -6.15, 1.50833),
    (-426.735, -4.0, None),  # 40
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
