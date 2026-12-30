"""Miniature camera lens, 6 elements, 4.036 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.45636, -0.019603927, 0.008197212, -0.01110326, 0.013327216, -0.010083296, 0.002899316, -0.00057677),
    2: (0.60709, -0.023293096, -0.001862369, 0.008686451, -0.000806692, -0.01280638, 0.008182688, -0.00165582),
    3: (-8.756, 0.004930058, -0.037085766, 0.003436121, 0.03706246, -0.071874814, 0.033587832, -0.00263418),
    4: (11.924, -0.054806049, -0.03047292, -0.035834876, 0.059267101, -0.067426693, 0.027664027, -0.001609566),
    5: (0.0, -0.080412317, -0.034539496, -0.059800014, -0.006744771, 0.028770121, 0.003996465, -0.001964043),
    6: (0.0, -0.045921484, 0.040373743, -0.13833777, 0.15359602, -0.087152202, 0.021016074, 1.33878e-07),
    7: (3.3402, -0.041947046, 0.051257843, 0.075204069, -0.056266513, -0.011231988, 0.020954775, -0.004419485),
    8: (-0.34786, 0.008879074, -0.034680194, 0.062767973, -0.036069545, 0.018498748, -0.002774827, 5.41833e-05),
    9: (-14.001, 0.008735072, -0.19283333, 0.36026966, -0.43268132, 0.30117413, -0.11157612, 0.016984034),
    10: (-105.72, -0.15930766, 0.23688279, -0.25779348, 0.1713256, -0.063751251, 0.0124, -0.000984),
    11: (-12.592, -0.15930766, 0.031140553, -0.002240038, -0.000272275, 1.39e-05, 7.66e-06, -7.04e-07),
    12: (-6.4422, -0.10942949, 0.016049778, -0.002988176, 0.000318329, -1.76e-05, 3.99e-07, -5.69e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.849, 0.268, 1.9885),  # 1
    (2.113, 0.301, None),
    (3.262, 0.352, 2.0831),
    (4.818, 0.34, None),
    (21.989, 0.357, 1.6616),  # 5
    (21.875, 0.168, None),
    (-2.858, 0.501, 1.53),
    (-1.479, 0.075, None),
    (-1.748, 0.231, 1.614),
    (-6.147, 0.19, None),  # 10
    (1.429, 0.774, 1.468),
    (1.782729, 0.724, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.702, None),  # 14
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
