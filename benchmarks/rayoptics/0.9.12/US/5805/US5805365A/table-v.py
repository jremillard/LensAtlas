"""Lithography system of four mirrors, 13.4 nm, NA 0.085, table V. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 892.267  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -6.573293e-11, 1.372166e-15, -5.280091e-20, 1.324229e-24, -1.427363e-29),
    2: (0.0, -3.432741e-11, 6.857198e-15, -4.041393e-19, 2.096367e-23, -5.597392e-28),
    3: (0.0, 8.12047e-09, 3.007218e-13, -1.453594e-17, -4.467772e-20, 2.026248e-23),
    4: (0.0, 9.9642e-11, 4.21549e-15, -1.169804e-18, 1.860431e-22, -1.150032e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1355.429, -214.8231, "mirror"),  # 1
    (-15648.0, 275.7488, "mirror"),
    (388.9355, -405.38, "mirror"),
    (521.7809, 455.38, "mirror"),  # 4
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
