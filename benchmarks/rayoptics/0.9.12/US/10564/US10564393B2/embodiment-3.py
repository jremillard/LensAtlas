"""Infrared lens, 4 elements, 2.51 mm, f/1.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.9509, 0.047657, 0.044791, -0.31528, 0.92014, -1.3879, 0.70026),
    3: (-52.504, 0.11408, -0.41206, 1.3008, -3.2604, 2.8459, 0.059787),
    5: (-125.44, -0.23122, -0.17162, 0.057875, -1.6347, 3.13, -3.8885),
    6: (-4.8591, -0.17096, 0.0536, -0.45947, 0.76499, -0.7359, 0.28817),
    7: (0.43595, 0.037854, -0.085938, -0.10363, 0.5887, -0.47059, 0.11763),
    8: (-1.0344, 0.18177, -0.26281, 0.13545, -0.0051831, 0.010104, -0.0070154),
    9: (-13.202, 0.041167, -0.21205, 0.21059, -0.10511, 0.025769, -0.002463),
    10: (-4.2385, -0.080619, 0.012802, 0.0082684, -0.0057591, 0.0012536, -9.4439e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (1.763, 0.401, 1.6127),
    (3.831, 0.076, None),
    (0.0, 0.414, None),
    (-12.829, 0.428, 1.6127),  # 5
    (-5.613, 0.264, None),
    (-1.548, 0.738, 1.6127),
    (-0.801, 0.032, None),
    (1.483, 0.443, 1.6127),
    (0.717, 0.64, None),  # 10
    (0.0, 0.3, 1.517),
    (0.0, 0.4, None),  # 12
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
