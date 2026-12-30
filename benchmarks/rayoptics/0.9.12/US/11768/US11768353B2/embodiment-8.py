"""Miniature camera lens, 4 elements, 2.78 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.2212, -0.065905, 0.62318, -10.028, 86.871, -462.1, 1521.1, -3017.3, 3301.1, -1529.1),
    3: (99.0, -0.23411, 0.8327, -7.0883, 38.378, -136.51, 312.16, -433.68, 327.9, -101.66),
    4: (-94.9027, -0.68461, 2.7392, -11.557, 26.858, -10.24, -104.56, 277.29, -300.61, 125.04),
    5: (4.3801, -0.8182, 3.2556, -12.392, 34.148, -66.31, 90.339, -81.637, 43.568, -10.33),
    6: (-99.0, -0.33947, 0.49873, 0.86527, -10.634, 39.897, -86.058, 109.36, -75.088, 21.343),
    7: (-1.0454, 0.71129, -2.6584, 9.1759, -23.421, 41.049, -47.502, 34.341, -13.915, 2.3952),
    8: (99.0, -0.58885, 1.1284, -1.4297, 1.0533, -0.34439, -0.034047, 0.062832, -0.018202, 0.0017977),
    9: (-5.3761, -0.28851, 0.39809, -0.40354, 0.26987, -0.11837, 0.033544, -0.0058662, 0.00056831, -2.2891e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.076, None),  # 1
    (1.7241, 0.7336, 1.55),
    (-84.7556, 0.2926, None),
    (6.9499, 0.2466, 1.67),
    (2.4083, 0.2458, None),  # 5
    (500.0, 0.7957, 1.55),
    (-0.6698, 0.03, None),
    (150.0, 0.4077, 1.55),
    (0.6703, 0.5199, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.348, None),  # 11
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
