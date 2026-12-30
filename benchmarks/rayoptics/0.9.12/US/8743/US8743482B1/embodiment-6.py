"""Miniature camera lens, 6 elements, 3.4 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.056752, -0.013891, 0.029066, -0.081949, -0.045365, 0.1429, -0.17076, 0.0),
    2: (-7.1978, -0.064029, 0.017833, -0.031141, -0.072141, 0.01643, -0.0095163, 0.0),
    4: (-20.0, 0.01545, 0.22601, -0.17647, -0.10925, 0.25649, -0.05642, 0.0),
    5: (0.0, 0.06359, 0.23489, -0.058441, -0.28601, 0.40457, -0.086851, 0.0),
    6: (-20.0, -0.25836, 0.017883, -0.029011, -0.10404, 0.023414, 1.1755e-09, 0.0),
    7: (-14.099, -0.19789, 0.038731, -0.1062, 0.013705, 0.021112, 1.1989e-09, 0.0),
    8: (-1.0, -0.093459, -0.0026896, 0.026045, -0.063898, -0.039897, 0.17528, -0.093055),
    9: (0.75899, -0.10648, 0.039869, 0.019864, 0.036402, -0.0084106, -0.005223, 0.0012247),
    10: (-4.124, -0.10996, -0.16808, 0.2728, -0.086053, -0.021499, 0.0085553, 0.00068936),
    11: (-0.57572, 0.067796, -0.068635, 0.029036, 0.015761, -0.0044981, -0.0046778, 0.0014845),
    12: (-20.0, -0.20344, 0.093386, -0.058985, 0.032721, -0.01006, 0.0016064, -0.00010665),
    13: (-5.4494, -0.075563, 0.033643, -0.012918, 0.0035739, -0.0006595, 6.7368e-05, -2.7394e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.473, 0.496, 1.57),  # 1
    (12.023, 0.014, None),
    (0.0, 0.091, None),
    (-4.202, 0.22, 1.64),
    (0.0, 0.256, None),  # 5
    (4.056, 0.298, 1.544),
    (3.489, 0.162, None),
    (-13.804, 0.594, 1.544),
    (-1.748, 0.267, None),
    (-1.07, 0.25, 1.64),  # 10
    (-1.485, 0.163, None),
    (2.0, 0.814, 1.535),
    (1.159, 0.476, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.205, None),  # 15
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
