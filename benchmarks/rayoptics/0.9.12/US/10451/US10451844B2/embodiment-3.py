"""Miniature camera lens, 6 elements, 4.531 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.1138, 0.016083, -0.010862, -0.0028982, 0.0137, -0.0059325, 0.0055515, -0.0026578),
    2: (19.714, -0.14376, 0.12892, -0.023718, -0.025354, 0.019195, 0.015821, 0.00097214),
    3: (22.636, -0.14494, 0.15832, -0.058916, -0.01954, 0.013121, 0.012773, -0.0054046),
    4: (4.5498, -0.065175, 0.093359, -0.026635, 0.0086117, -0.043761, 0.038581, -0.0077379),
    5: (0.0, -0.06482, -0.0022943, -0.0023419, -0.014667, 0.023952, -0.02414, 0.014684),
    6: (1.8402, -0.073107, -0.013576, 0.0021203, 0.0010142, -0.01388, 0.0096024, -0.0021776),
    7: (-62.476, -0.12354, 0.070558, -0.014038, -0.00010304, 0.0025149, -0.0012693, 0.00016704),
    8: (-1.7359, -0.12257, 0.060743, -0.00087636, -0.0021219, -0.00033004, 0.00011527, 3.6666e-06),
    9: (-0.97644, -0.059921, -0.00085184, -0.00051573, -0.00094814, 0.00058201, -0.00019138, 2.3782e-05),
    10: (-4959.1, 0.033097, -0.03191, 0.0090205, -0.0015428, 0.00017978, -1.5646e-05, 8.5657e-07),
    11: (-1.6641, 0.021766, -0.01572, 0.0058187, -0.00098922, 9.007e-05, -4.1251e-06, 1.0957e-07),
    12: (-201.35, 0.0057594, -0.0083594, 0.0026444, -0.00051175, 5.2779e-05, -2.6511e-06, 5.9615e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.909, 0.676, 1.5439),  # 1
    (5.269, 0.075, None),
    (5.638, 0.275, 2.1021),
    (3.588, 0.315, None),
    (-32.567, 0.544, 1.5439),  # 5
    (-4.123, 0.282, None),
    (-5.416, 0.173, 1.6355),
    (-6.068, 0.388, None),
    (2.879, 0.43, 1.5352),
    (-28.876, 0.802, None),  # 10
    (-1.389, 0.203, 1.5352),
    (-8.579, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.602, None),  # 14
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
