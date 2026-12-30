"""Five-mirror projection system for extreme ultraviolet light, NA 0.18, 1/4x. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 351.14151  # of the object

ASPHERES = {  # surface: K, A6, A8
    1: (1.626111, 3.4982e-16, -7.10116e-22),
    2: (0.339465, 5.75903e-15, 9.51256e-20),
    3: (0.026174, 1.14397e-17, 7.74632e-23),
    4: (2.592761, -9.00925e-15, -2.72277e-19),
    5: (0.346595, -9.70172e-16, -1.56756e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1277.3186526843, -292.381122, "mirror"),  # 1
    (-417.6341858639, 504.794891, "mirror"),
    (-757.3290518998, -496.445439, "mirror"),
    (-448.0969323284, 193.582965, "mirror"),
    (-392.0261873493, -260.692804, "mirror"),  # 5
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
