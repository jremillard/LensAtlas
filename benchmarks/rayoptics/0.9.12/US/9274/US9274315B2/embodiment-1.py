"""Miniature camera lens, 6 elements, 7.28 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 4
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.00061278, -0.00015982, -7.7128e-05, 2.245e-05, -4.8753e-06),
    3: (0.0, 0.006343, -0.0037644, 0.00074794, -2.6608e-05, 0.0),
    6: (0.0, 0.006343, -0.0037644, 0.00074794, -2.6608e-05, 0.0),
    7: (0.0, -0.0077204, -0.0032185, 0.00048381, -1.2022e-05, 0.0),
    8: (0.0, -0.0067565, -0.0036546, 0.00039967, 2.3469e-05, 6.3768e-06),
    9: (0.0, 0.006343, -0.0020212, 0.00076024, -0.00020097, 2.5248e-05),
    10: (0.0, -0.0020939, -7.4096e-06, -1.1555e-05, -7.0384e-06, 1.2354e-07),
    11: (0.0, -0.0044975, -0.0003112, -5.6572e-05, -7.3479e-06, 0.0),
    12: (0.0, 0.0005536, -0.0035033, 0.00064474, -8.0283e-05, 0.0),
    13: (-4.8889, -0.029802, 0.0086816, -0.0019996, 0.00025765, -1.2165e-05),
    15: (0.0, -0.020052, 0.002479, -4.6585e-05, -6.3522e-06, 2.6544e-07),
    16: (-6.8214, -0.011479, 0.0013131, -9.603e-05, 3.4654e-06, -4.9424e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (3.579, 1.182, 1.531),
    (-257.005, 0.04, None),
    (0.0, 0.007, None),
    (0.0, 0.033, None),  # 5
    (512.123, 1.0, 1.531),
    (-18.705, 0.186, None),
    (-18.937, 0.45, 1.633),
    (7.032, 0.264, None),
    (8.879, 0.778, 1.633),  # 10
    (11.078, 0.542, None),
    (-24.499, 1.758, 1.531),
    (-1.664, 0.202, None),
    (0.0, 0.0, None),
    (-15.381, 1.0, 1.531),  # 15
    (1.749, 0.558, None),
    (0.0, 0.5, 1.517),
    (0.0, 1.09, None),  # 18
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
