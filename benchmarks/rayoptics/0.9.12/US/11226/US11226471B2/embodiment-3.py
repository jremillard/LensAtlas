"""Wide-angle lens, 5 elements, 2.23 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.10104, -0.075686, 0.046954, -0.020524, 0.0056172, -0.00084995, 5.3751e-05),
    2: (0.0, 0.15784, -0.12188, 0.177, -0.17882, 0.11239, -0.035806, 0.0045041),
    4: (0.0, 0.0016458, -0.030232, 0.044231, -0.030942, 0.0081222, 0.00024475, -0.00031358),
    5: (0.0, 0.008414, -0.0032979, -0.00089285, 0.000516, -0.00064042, 0.00028798, -4.341e-05),
    6: (0.0, -0.019357, 0.0091354, -0.0016958, -3.0318e-05, -8.4134e-06, 9.1002e-06, -7.9786e-07),
    7: (0.0, -0.021365, -0.019303, 0.014527, -0.0052248, 0.00092924, -8.4048e-05, 3.1848e-06),
    8: (0.0, 0.067095, -0.043791, 0.017322, -0.0055388, 0.0010094, -8.54e-05, 1.8279e-06),
    9: (0.0, 0.12311, -0.11135, 0.06352, -0.023843, 0.0054202, -0.00066174, 3.3489e-05),
    10: (0.0, 0.066044, -0.10506, 0.061482, -0.031293, 0.010155, -0.0016932, 0.0001104),
    11: (0.0, 0.0084803, -0.012274, -0.01493, 0.008686, -0.001947, 0.00020546, -8.7448e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-10.675, 0.4997, 1.53),  # 1
    (2.6353, 0.9039, None),
    (0.0, 0.05, None),
    (6.6892, 1.4936, 1.62),
    (-2.7068, 0.2717, None),  # 5
    (4.0625, 0.3678, 1.53),
    (2.708, 0.5451, None),
    (9.4532, 1.1391, 1.62),
    (-3.5515, 0.1074, None),
    (2.4628, 0.9017, 1.53),  # 10
    (2.4567, 0.555, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.7942, None),  # 13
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
