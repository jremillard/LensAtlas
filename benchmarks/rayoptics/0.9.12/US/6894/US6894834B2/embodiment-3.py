"""Extreme ultraviolet lens with 6 pierced mirrors, 100 times smaller, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.99  # no value depends on it
DISTANCE = 1954.1364  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (3.993966, -1.25979e-07, -2.40984e-10, -2.22973e-13, -1.92806e-16, 0.0, 0.0),
    2: (-0.072178, 9.97447e-11, 5.58371e-16, 2.94983e-21, 2.11781e-27, 1.14313e-31, 1.09251e-37),
    3: (177.846664, -4.2702e-08, 3.95468e-12, 3.32517e-20, -6.96347e-20, 1.24958e-24, 9.52941e-28),
    4: (0.27992, 5.46076e-09, 3.59983e-13, 5.29416e-18, -6.95655e-23, 1.93949e-25, 2.44723e-30),
    5: (-0.69606, 0.0, -3.6621e-16, -3.54668e-22, -1.33788e-27, -2.47308e-33, -1.25578e-38),
    6: (-1.256318, -1.93114e-11, -1.38066e-15, 2.59583e-21, -5.18058e-27, 7.4852e-33, 6.5471e-39),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (68.809107, -450.8028, "mirror"),  # 1
    (466.20916, 538.6037, "mirror"),
    (-1048.8997, -68.8878, "mirror"),
    (123.66657, 375.9476, "mirror"),
    (-661.83527, -269.5548, "mirror"),  # 5
    (540.40033, 309.5553, "mirror"),  # 6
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
