"""Miniature camera lens, 7 elements, 4.543 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -0.015, 0.003, -0.065, 0.073, -0.067, 0.013),
    3: (0.0, -0.14, 0.238, -0.381, 0.289, -0.116, 0.015),
    4: (0.0, -0.256, 0.528, -0.639, 0.477, -0.168, 0.019),
    5: (-8.131, -0.12, 0.332, -0.347, 0.222, -0.047, 0.0),
    6: (0.0, -0.09, 0.01, -0.022, 0.022, -0.02, 0.019),
    7: (0.0, -0.055, -0.012, 0.014, -0.018, 0.024, -0.01),
    8: (-1.897, -0.026, 0.023, -0.017, 0.011, -0.001, -0.002),
    9: (-0.498, -0.026, 0.03, -0.011, -0.002, 0.003, 0.001),
    10: (0.055, 0.058, 0.011, 0.002, 0.002, 0.001, 0.0),
    11: (-0.432, 0.038, 0.016, 0.003, -0.004, 0.001, 0.0),
    12: (0.0, -0.088, -0.01, 0.015, -0.009, 0.002, 0.0),
    13: (0.0, -0.098, 0.016, -0.004, 0.0, 0.0, 0.0),
    14: (-14.574, -0.144, 0.023, 0.007, -0.003, 0.0, 0.0),
    15: (-7.68, -0.086, 0.022, -0.003, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8598, 0.518, 1.544),  # 1
    (9.0224, 0.105, None),
    (3.9767, 0.22, 1.635),
    (2.3118, 0.327, None),
    (6.3324, 0.47, 1.544),  # 5
    (-4.4884, 0.341, None),
    (-1.2726, 0.22, 1.635),
    (-1.9772, 0.162, None),
    (-1.5843, 0.22, 1.544),
    (-1.7015, 0.1, None),  # 10
    (2.6609, 0.519, 1.635),
    (2.9085, 0.371, None),
    (2.34792, 0.641, 1.544),
    (1.64465, 0.438, None),
    (0.0, 0.3, 1.517),  # 15
    (0.0, 0.503, None),  # 16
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
