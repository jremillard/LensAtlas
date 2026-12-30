"""Projection lens, 16 elements, focal length 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.2, 0.003022, 0.0029115, -0.00028024, -7.5767e-05, 1.8215e-05, -9.8768e-07, -7.027e-08, 8.0884e-09, -4.0506e-11, -1.0257e-11),
    2: (-3.7978, 0.0024579, 0.0019516, -0.00038784, 2.2987e-05, 1.8277e-07, -7.1215e-07, 1.098e-07, 3.9677e-09, -1.5013e-09, 6.6263e-11),
    3: (0.0, 0.0, 0.00085666, 0.0, -1.6275e-06, 0.0, -7.4709e-08, 0.0, 1.0756e-09, 0.0, 0.0),
    4: (0.0, 0.0, 0.0021021, 0.0, -4.4386e-05, 0.0, 1.7894e-06, 0.0, -1.9742e-08, 0.0, 0.0),
    20: (0.0, 0.0, 0.0044614, -0.0020676, 0.00060634, 0.00080381, -0.00074068, 0.00020879, -1.3576e-05, 0.0, 0.0),
    21: (0.0, 0.0, 0.0058016, -0.0048, 0.0048221, -0.0023864, 0.00039535, 7.024e-05, -2.4608e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-12.5126, 1.1673, 1.491),  # 1
    (42.1144, 1.3938, None),
    (-27.3283, 0.8886, 1.491),
    (193.4947, 1.7157, None),
    (22.1926, 0.5575, 1.79516),  # 5
    (4.6686, 2.3604, None),
    (-12.9856, 0.4704, 1.65866),
    (4.4421, 3.6537, 1.71028),
    (-4.4421, 0.392, 1.83499),
    (234.6581, 14.943, None),  # 10
    (14.6919, 0.8576, 1.84666),
    (231.6613, 2.6134, None),
    (0.0, 2.9419, None),
    (-6.8793, 0.2091, 1.79627),
    (-83.296, 0.0607, None),  # 15
    (4.2134, 1.4901, 1.61636),
    (-3.6409, 0.2091, 1.79999),
    (3.9031, 1.5754, 1.497),
    (-3.9031, 0.0523, None),
    (-6.8795, 0.4705, 1.51007),  # 20
    (-14.5104, 0.0533, None),
    (8.7287, 1.6983, 1.497),
    (-2.8562, 0.2265, 1.8),
    (4.6797, 1.438, 1.48749),
    (-9.1852, 0.0523, None),  # 25
    (10.064, 1.7419, 1.497),
    (-5.0926, 3.8504, None),
    (0.0, 7.0214, 1.5168),
    (0.0, 0.01320001, None),  # 29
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
