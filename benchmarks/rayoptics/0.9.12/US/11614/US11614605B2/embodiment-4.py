"""Infrared lens with four plastic lenses, 4 elements, 3.6 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.92397, -0.0060447, 0.0060354, 0.0012781, -0.0018471, 0.00019184, 6.7456e-05, -2.7689e-07),
    2: (-0.25617, -0.033614, -0.010597, 0.010058, -0.0029441, -0.0006348, -9.8524e-05, 0.00023715),
    4: (-1.2263, -0.038963, 0.047851, -0.12312, 0.13206, -0.089063, 0.032521, -0.0044845),
    5: (2.8172, -0.0090749, -0.024294, 0.0097045, -0.020514, 0.0085069, 0.00024898, -0.00029577),
    6: (-69.096, -0.027624, -0.0076814, 0.054973, -0.10948, 0.085829, -0.032602, 0.0046063),
    7: (-1.0893, 0.089962, -0.096546, 0.09619, -0.074862, 0.034766, -0.0086574, 0.00095165),
    8: (-12.554, -0.056152, -0.0056476, 0.0063783, 0.00049051, -0.00074715, 0.00014279, -8.6941e-06),
    9: (-6.3604, -0.02554, -0.013585, 0.0094179, -0.0027597, 0.00041691, -3.0282e-05, 7.2385e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.872, 0.575, 1.6202),  # 1
    (2.308, 0.404, None),
    (0.0, -0.012, None),
    (2.244, 0.448, 1.6202),
    (3.784, 0.982, None),  # 5
    (-3.22, 0.427, 1.6202),
    (-1.62, 0.026, None),
    (1.905, 0.505, 1.6202),
    (1.212, 1.082, None),
    (0.0, 0.203, 1.51),  # 10
    (0.0, 0.15, None),  # 11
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
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
