"""Miniature camera lens, 6 elements, 4.41 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.56676, 0.00073265, 0.0014302, -0.037425, -0.010006, 0.0055737, 0.028416, -0.025812),
    2: (1.8655, -0.1378, 0.10278, -0.038667, -0.036053, 0.011813, 0.0087308, -0.010662),
    3: (12.969, -0.15114, 0.18688, -0.052448, -0.026271, 0.0068471, 0.011074, -0.014184),
    4: (5.2684, -0.047137, 0.085577, -0.039857, 0.014682, -0.022695, 0.045087, -0.038539),
    5: (0.0, -0.059415, -0.015571, -0.021109, -0.023232, 0.028473, -0.018894, 0.011267),
    6: (-0.6842, -0.073321, -0.036211, 0.0058407, 0.0050216, -0.01365, 0.0084684, -0.0022383),
    7: (-59.284, -0.1308, 0.077192, -0.011057, -0.0008268, 0.0017882, -0.0013724, 0.00027624),
    8: (-58.894, -0.10981, 0.057043, -0.0036394, -0.0022449, -5.3448e-05, 0.00019101, -2.7756e-05),
    9: (-2.2259, -0.063558, 0.0012411, -0.0011483, -0.0013498, 0.00065751, -0.00016039, 4.0541e-06),
    10: (0.0, 0.028844, -0.031327, 0.0089781, -0.0015657, 0.00017592, -1.5513e-05, 1.0517e-06),
    11: (-1.2944, 0.019674, -0.01547, 0.0059415, -0.00097324, 9.1614e-05, -4.2275e-06, -2.8836e-08),
    12: (-7.5092, 0.0057114, -0.0082361, 0.0026975, -0.00050566, 5.3023e-05, -2.6844e-06, 5.0159e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.86, 0.449, 1.5439),  # 1
    (5.218, 0.047, None),
    (4.723, 0.2, 1.6448),
    (2.894, 0.437, None),
    (12.164, 0.588, 1.5439),  # 5
    (-4.294, 0.251, None),
    (-4.783, 0.312, 2.1019),
    (-6.892, 0.446, None),
    (2.723, 0.491, 1.5352),
    (13.843, 0.961, None),  # 10
    (-1.471, 0.317, 1.713),
    (-8.494, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.14, None),  # 14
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
