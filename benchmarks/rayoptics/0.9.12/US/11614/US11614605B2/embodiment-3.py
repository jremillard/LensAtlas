"""Infrared lens with four plastic lenses, 4 elements, 3.37 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.98054, -0.0069562, 0.0048781, -0.00013952, -0.0020793, 0.00029454, 0.00016538, -7.7046e-05),
    2: (-0.36778, -0.034899, -0.013071, 0.0088444, -0.0037924, -0.0012608, -0.00013444, 0.00049264),
    4: (-1.5003, -0.026771, -0.014077, -0.0074414, -0.0051498, 0.001171, 0.00038316, 0.00038923),
    5: (2.5833, -0.0083561, -0.016059, -0.019426, 0.0069671, -0.0010113, 0.00035772, 6.2708e-05),
    6: (-51.515, -0.015742, 0.042257, -0.070795, 0.051438, -0.020683, 0.0036623, -0.00033184),
    7: (-1.1978, 0.09283, -0.058381, 0.027359, -0.0072445, 0.0016739, -0.00052477, 8.8103e-05),
    8: (-10.873, -0.051158, -0.0057826, 0.0063893, 0.00050883, -0.00074377, 0.00014279, -8.9652e-06),
    9: (-5.528, -0.02236, -0.01337, 0.0094054, -0.0027553, 0.00041825, -3.0218e-05, 7.0435e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.925, 0.489, 1.6203),  # 1
    (2.372, 0.25, None),
    (0.0, 0.129, None),
    (2.576, 0.528, 1.6203),
    (5.064, 0.977, None),  # 5
    (-3.913, 0.445, 1.6203),
    (-1.519, 0.028, None),
    (2.107, 0.57, 1.6203),
    (1.162, 0.871, None),
    (0.0, 0.3, 1.51),  # 10
    (0.0, 0.2, None),  # 11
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
