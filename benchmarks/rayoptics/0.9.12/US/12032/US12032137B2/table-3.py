"""Camera lens, 5 elements, 17.35 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.9  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.9876, 0.0016341, -9.2387e-06, 1.9395e-05, -1.2239e-05, 2.7753e-06, -2.9732e-07, 5.3972e-09, 9.7543e-10, -4.2387e-11),
    2: (-8.4049, 0.001506, 0.001252, -0.00086306, 0.0003285, -8.1103e-05, 1.2303e-05, -1.0914e-06, 5.1781e-08, -1.0126e-09),
    3: (6.764, -0.013399, 0.0054673, -0.0013668, 0.00032918, -7.6835e-05, 1.2818e-05, -1.2554e-06, 6.3548e-08, -1.2792e-09),
    4: (-2.1983, -0.018167, 0.0038502, 0.00042505, -0.00024608, -1.6472e-05, 2.3113e-05, -4.8172e-06, 4.0746e-07, -1.1327e-08),
    5: (-9.5482, 0.0073228, -0.0066525, 0.0028144, -0.00061889, -2.9824e-05, 4.0674e-05, -7.7783e-06, 5.5832e-07, -7.7084e-09),
    6: (99.0, 0.014315, -0.036085, 0.036702, -0.022122, 0.0082861, -0.001975, 0.00029305, -2.4778e-05, 9.1455e-07),
    7: (99.0, 0.0011373, -0.030092, 0.037969, -0.024462, 0.0095489, -0.0023449, 0.00035504, -3.0296e-05, 1.1093e-06),
    8: (1.5182, -0.01029, 0.0052994, -0.00012481, -0.00095549, 0.00068164, -0.00025483, 5.4502e-05, -6.2008e-06, 2.8076e-07),
    9: (-5.0389, -0.0061151, 0.00012154, 0.00044523, -0.00027848, 0.00011932, -3.2882e-05, 5.538e-06, -5.1585e-07, 2.0272e-08),
    10: (-15.3324, 0.00038806, -0.0022347, 0.0010855, -0.00040385, 0.00011788, -2.3967e-05, 3.1014e-06, -2.2517e-07, 6.8575e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.5001, 1.8, 1.54),  # 1
    (-10.3032, 0.164, None),
    (-22.5216, 0.788, 1.62),
    (3.8245, 0.838, None),
    (6.2567, 0.8955, 1.68),  # 5
    (-148.6229, 0.04, None),
    (22.2764, 1.0272, 1.62),
    (4.9115, 2.5132, None),
    (4.9257, 0.8287, 1.54),
    (5.4916, 7.0647, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.3434, None),  # 12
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
