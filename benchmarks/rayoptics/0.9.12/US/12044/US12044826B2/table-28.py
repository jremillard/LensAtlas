"""Miniature camera lens, 5 elements, 5.03 mm, f/2.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1902, 0.0034618, 0.0075704, -0.022391, 0.053449, -0.080582, 0.077534, -0.046386, 0.015727, -0.0023279),
    2: (7.1679, -0.033451, 0.020143, -0.031095, 0.10201, -0.22594, 0.29866, -0.23259, 0.098296, -0.017436),
    3: (83.3037, -0.067433, 0.06963, -0.037874, 0.092998, -0.23865, 0.33107, -0.25954, 0.10976, -0.019681),
    4: (9.0072, -0.047252, 0.079874, -0.11021, 0.34493, -0.73657, 0.93856, -0.70468, 0.29076, -0.050852),
    5: (-97.2583, -0.057869, 0.014747, -0.062824, 0.17688, -0.32076, 0.35798, -0.23303, 0.07987, -0.010187),
    6: (-4.4769, -0.046585, -0.023793, 0.087556, -0.19312, 0.25599, -0.21021, 0.10491, -0.029198, 0.0035016),
    7: (-18.9264, -0.0026664, -0.021202, 0.017526, -0.011341, 0.0044899, -0.0011275, 0.00017564, -1.5004e-05, 5.2264e-07),
    8: (-99.0, -0.0071122, 0.0013622, -0.00048491, -0.0002287, 0.00012399, -2.3286e-05, 2.2574e-06, -1.1497e-07, 2.4563e-09),
    9: (-15.7048, -0.10236, 0.017524, 0.0021937, -0.0013187, 0.0002387, -2.36e-05, 1.3601e-06, -4.2965e-08, 5.7627e-10),
    10: (-5.4821, -0.05744, 0.017678, -0.0043918, 0.00076357, -8.3568e-05, 5.3734e-06, -1.8464e-07, 2.6609e-09, -2.615e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9553, 0.6824, 1.55),  # 1
    (7.6732, 0.1922, None),
    (14.3144, 0.2621, 1.67),
    (4.5063, 0.3941, None),
    (-18.1671, 0.6095, 1.57),  # 5
    (-4.8702, 1.0503, None),
    (7.4556, 0.9383, 1.55),
    (6.3977, 0.3121, None),
    (2.3281, 0.6, 1.54),
    (1.4304, 0.4238, None),  # 10
    (0.0, 0.2963, 1.52),
    (0.0, 0.379, None),  # 12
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
