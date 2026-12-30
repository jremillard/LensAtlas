"""Miniature camera lens, 4 elements, 4.24 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.94528, 0.0212366, -0.00275958, 0.000188082, -5.7692e-06, 1.83495e-08, 0.0, 0.0),
    2: (-1.04185, 0.029818, 0.00183102, -0.00225581, 0.00093941, -0.000128065, 1.02269e-05, 0.0),
    6: (-1.0, -0.160581, 0.1051, -0.0551268, 0.0196093, -0.00997343, 0.00466106, -0.000938111),
    7: (-13.2234, -0.053605, 0.0426331, -0.00516468, -0.00515517, 0.00202829, -3.64831e-05, -7.14047e-05),
    8: (-1.0, 0.00686188, -0.0177352, 0.0194171, -0.00537792, -0.000686504, 0.000654031, -0.000101965),
    9: (-0.119102, 0.0125931, 0.00117631, -0.00316974, 0.00454995, -0.00205658, 0.000474514, -4.98153e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.30817, 1.437, 1.53),  # 1
    (1.13877, 4.3, None),
    (0.0, 0.07, None),
    (2.2728, 1.257, 1.517),
    (-4.9363, 0.511, None),  # 5
    (12.225, 0.3, 1.632),
    (2.48465, 0.55, None),
    (21.7659, 0.676, 1.53),
    (-4.3267, 2.0, None),
    (0.0, 0.3, 1.517),  # 10
    (0.0, 0.5, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.806, None),  # 13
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
