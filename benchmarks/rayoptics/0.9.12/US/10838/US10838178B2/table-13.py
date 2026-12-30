"""Miniature camera lens, 6 elements, 1.045 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.052  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.010699, -0.00092638, 2.214e-05, 3.0406e-06),
    4: (0.0, -0.0089024, 0.004358, -0.0017244, -0.0013503),
    5: (0.0, -0.058009, 0.0048223, 0.0038441, -0.00064467),
    6: (0.0, -0.012365, 0.020117, -0.0081333, 0.0016764),
    8: (0.0, -0.0068753, 0.004335, 0.0088663, -0.0034129),
    9: (0.0, -0.052651, 0.095986, -0.030973, 0.0032241),
    10: (0.0, -0.14356, 0.080078, -0.0304, 0.00097771),
    11: (0.0, -0.094785, 0.022268, -0.0080751, 0.00046429),
    12: (0.0, -0.080829, 0.02594, -0.0070775, 0.0004997),
    13: (0.0, 0.011293, 0.0016412, 0.0020493, 0.00048272),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.6, 1.3, 1.589),  # 1
    (3.728, 1.771, None),
    (5000.0, 0.582, 1.544),
    (1.541, 1.3, None),
    (-3.051, 1.345, 1.64),  # 5
    (-2.126, 0.384, None),
    (0.0, 0.584, None),
    (3.111, 1.254, 1.544),
    (-1.534, 0.066, None),
    (-2.452, 0.48, 1.64),  # 10
    (1.836, 0.053, None),
    (2.036, 1.616, 1.544),
    (-1.883, 1.001, None),
    (0.0, 0.9, 1.5168),
    (0.0, 0.3, None),  # 15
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
