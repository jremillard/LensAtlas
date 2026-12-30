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
    1: (0.2105, -0.066921, 0.63813, -9.9791, 85.905, -460.28, 1531.1, -3063.4, 3367.0, -1560.4),
    2: (0.0, -0.23543, 0.94381, -9.5304, 61.172, -251.54, 649.56, -1010.1, 861.08, -308.42),
    3: (-94.7702, -0.66448, 2.3862, -7.9452, 1.6471, 99.158, -393.98, 733.41, -694.39, 268.33),
    4: (4.6208, -0.77751, 3.1039, -11.979, 33.028, -64.516, 92.443, -94.197, 60.727, -18.298),
    5: (-99.0, -0.30809, 0.76278, -2.1661, 5.2389, -8.9415, 5.2523, 7.683, -13.017, 5.3273),
    6: (-1.0642, 0.87775, -3.6403, 13.432, -35.937, 64.72, -75.708, 54.74, -22.07, 3.7753),
    7: (-99.0, -0.45633, 0.78681, -0.92554, 0.57557, -0.050238, -0.1488, 0.089852, -0.021709, 0.0019974),
    8: (-5.6143, -0.26226, 0.34326, -0.34449, 0.23088, -0.10165, 0.028748, -0.004957, 0.00046409, -1.7437e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7085, 0.7213, 1.55),  # 1
    (-163.9002, 0.2936, None),
    (6.8189, 0.2403, 1.67),
    (2.4588, 0.2445, None),
    (-30.854, 0.8105, 1.55),  # 5
    (-0.6427, 0.0324, None),
    (-19.7552, 0.4141, 1.55),
    (0.6737, 0.5177, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3457, None),  # 10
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
