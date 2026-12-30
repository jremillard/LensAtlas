"""Miniature camera lens, 5 elements, 1.97 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-36.15, 0.34338, -0.40581, 0.50841, -0.46433, 0.27918, -0.093571, 0.012517),
    3: (-99.5, 0.65085, -0.069346, -3.7883, 19.142, -43.618, 50.757, -23.407),
    5: (4.3931, -0.017385, 0.26026, -4.3597, 27.076, -87.873, 110.27, 0.0),
    6: (-1.0971, -0.0011424, 0.50867, -2.4419, 4.7521, -5.1328, 2.2027, 0.0),
    7: (-10.984, -0.25718, 0.56594, -1.2266, 1.5816, -1.2349, 0.36394, 0.0),
    8: (-1.8612, -0.28276, 0.34401, -0.27096, 0.10164, -0.0098766, -0.0030624, 0.0),
    9: (1.8107, 0.22416, -0.17599, -0.019957, 0.26167, -0.2479, 0.09822, -0.014868),
    10: (-1.171, 0.092094, 0.043696, -0.16207, 0.14335, -0.041278, 0.00080252, 0.0008391),
    11: (-9.2524, -0.1682, 0.044042, -0.027066, 0.016463, -0.0048835, 0.00072015, -4.3498e-05),
    12: (-3.9277, -0.13794, 0.059372, -0.01823, 0.0032113, -0.00024931, -4.6e-06, 1.3709e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (-2.864, 0.326, 1.54),
    (82.55, 0.602, None),
    (0.0, 0.006, None),
    (4.597, 1.007, 1.54),  # 5
    (-1.008, 0.03, None),
    (3.642, 0.298, 1.66),
    (1.444, 0.394, None),
    (-2.751, 0.773, 1.54),
    (-1.003, 0.345, None),  # 10
    (1.208, 0.313, 1.66),
    (0.679, 0.5, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.318, None),  # 14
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
