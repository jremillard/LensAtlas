"""Miniature camera lens, 6 elements, 6.1 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-3.431, 0.058559, -0.017498, 0.02028, -0.021356, 0.015967, -0.0070539, 0.0015656, -8.0141e-05, -1.9842e-05),
    2: (50.0, -0.18307, 0.61957, -1.1906, 1.6115, -1.514, 0.95911, -0.38908, 0.090873, -0.0092543),
    3: (-99.0, -0.17548, 0.53909, -1.109, 1.57, -1.5079, 0.96711, -0.39591, 0.093245, -0.0095743),
    4: (-99.0, 0.10375, -0.07096, -0.3118, 0.80482, -0.91665, 0.61984, -0.25859, 0.061379, -0.0062765),
    6: (-92.7156, 0.33234, -0.40188, 0.067934, 0.56471, -0.80662, 0.53321, -0.17112, 0.012609, 0.004187),
    7: (50.0, 0.37861, -0.86052, 1.6037, -2.7397, 4.1692, -4.7612, 3.5909, -1.562, 0.29143),
    8: (-47.2497, -0.092863, -0.26836, 0.75243, -1.7097, 3.1865, -4.0238, 3.1961, -1.4583, 0.28955),
    9: (18.4556, -0.11227, -0.067749, 0.19183, -0.15386, 0.10492, -0.051994, 0.0068558, 0.0048549, -0.0021088),
    10: (0.8788, -0.070036, -0.02065, 0.071521, -0.14071, 0.15117, -0.089937, 0.029965, -0.0052165, 0.00036809),
    11: (-3.749, -0.086321, 0.061914, -0.04519, 0.010751, 0.0072221, -0.0063959, 0.0021102, -0.00034123, 2.2495e-05),
    12: (-2.7115, -0.11374, 0.051748, 0.0014125, -0.015256, 0.0080532, -0.0019686, 0.00023842, -1.1259e-05, -6.3441e-08),
    13: (-17.0112, -0.088067, 0.032314, -0.0045796, -0.0014239, 0.00062162, -7.0196e-05, 1.9795e-06, 2.381e-07, 3.4104e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9062, 1.0357, 1.55),  # 1
    (-19.5497, 0.03, None),
    (40.4428, 0.33, 1.68),
    (100.0, 0.1399, None),
    (0.0, 0.0521, None),  # 5
    (-3.7312, 0.3005, 1.55),
    (33.2066, 0.3759, None),
    (11.3197, 0.279, 1.68),
    (5.1933, 0.7869, None),
    (5.8259, 0.5013, 1.55),  # 10
    (2.9864, 0.5211, None),
    (3.9688, 0.5876, 1.68),
    (3.8435, 0.3023, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5343, None),  # 15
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
