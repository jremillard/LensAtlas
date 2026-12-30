"""Projection lens, 5 elements, 8.888 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.44  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.0029189, 0.00023684, -2.7969e-06, -2.4992e-07, 5.6704e-09),
    2: (0.0, -0.0037671, 0.0003146, 4.6075e-06, -1.1296e-06, 7.9349e-08),
    3: (0.0, -0.0010876, 0.00012826, -1.2169e-06, 2.9461e-07, -2.0421e-08),
    4: (0.0, 0.0031777, -5.5366e-05, 1.8156e-05, -1.4191e-06, 8.4107e-08),
    8: (0.0, 0.00085359, -0.00028994, 3.7125e-05, -3.5106e-06, 1.3944e-07),
    9: (0.0, -0.0048296, 3.5864e-06, 6.5949e-06, -3.715e-06, 4.469e-08),
    10: (0.0, -0.00017855, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.296193, 0.7, 1.53116),  # 1
    (5.649228, 2.588363, None),
    (-4.46544, 3.489375, 1.53116),
    (-3.8525, 0.1, None),
    (0.0, 0.1, None),  # 5
    (5.951511, 2.258944, 1.772454),
    (-28.4526, 0.1, None),
    (28.37077, 0.989484, 1.631919),
    (3.223802, 6.997602, None),
    (7.756468, 2.910413, 1.53116),  # 10
    (-240.875, 0.430301, None),
    (0.0, 0.4, 1.508469),
    (0.0, 0.306, None),  # 13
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
