"""Miniature camera lens, 6 elements, 4.28 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.085, -0.0361, 0.00533, 0.00632),
    3: (0.0, -0.0357, 0.00873, -0.0241, 0.0235),
    4: (0.0, 0.0442, 0.0127, -0.031, -0.0144),
    5: (0.0, -0.0424, -0.02, 0.0105, -0.0116),
    6: (0.0, -0.114, 0.0237, 0.0197, 0.00428),
    7: (0.0, -0.0893, 0.0104, -0.00413, -0.00142),
    8: (0.0, -0.0228, -0.00335, 0.0252, -0.00785),
    9: (0.0, -0.134, 0.0855, -0.00749, 0.00226),
    10: (0.0, -0.138, 0.0511, -0.0206, 0.00373),
    11: (0.0, 0.121, -0.0742, 0.0216, -0.0016),
    12: (0.0, 0.0973, -0.105, 0.0425, -0.00573),
    13: (0.0, -0.0813, 0.00891, -0.000178, -8.58e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (4.993, 0.421, 1.553),
    (-4.538, 0.05, None),
    (-362.542, 0.634, 1.544),
    (-2.196, 0.05, None),  # 5
    (-4.304, 0.3, 1.615),
    (8.241, 0.503, None),
    (-1.803, 0.523, 1.606),
    (-3.616, 0.166, None),
    (5.827, 0.837, 1.544),  # 10
    (-1.782, 0.516, None),
    (-2.055, 0.3, 1.519),
    (2.814, 0.3, None),
    (0.0, 0.3, 1.516),
    (0.0, 0.6, None),  # 15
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
