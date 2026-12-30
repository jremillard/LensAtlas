"""Wide-angle lens, 4 elements, 1.73 mm, f/1.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.087  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.00454, -0.00053624, -1.491e-05, 1.7887e-05, -2.5896e-06, 1.5808e-07, -3.6392e-09),
    2: (-1.1275, 0.044641, -0.032483, 0.056725, -0.049217, 0.023141, -0.0053211, 0.00045733),
    3: (0.0, -0.03287, -0.0095164, 0.047532, -0.068414, 0.048439, -0.016496, 0.0021575),
    4: (0.0, -0.03148, 0.14375, -0.37668, 0.65893, -0.66403, 0.35847, -0.078597),
    6: (-2.5714, -0.012423, 0.0040228, -0.00080603, -0.0043021, 0.0041936, -0.0014591, 0.00017929),
    7: (-0.5071, 0.0083009, -0.0051026, 0.00082095, 0.0001176, -0.00012137, 1.6078e-05, 8.7169e-07),
    8: (0.3209, 0.0052285, -0.0020828, -0.0014501, 0.0010758, -0.00033693, 4.9948e-05, -2.8871e-06),
    9: (0.0, 0.015788, 0.0028522, -0.0029971, 0.0015274, -0.00048658, 7.6796e-05, -4.6875e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (21.6534, 0.7361, 1.53),  # 1
    (1.6307, 1.4591, None),
    (48.6117, 0.5921, 1.62),
    (17.1507, 0.2643, None),
    (0.0, 0.414, None),  # 5
    (7.5808, 1.8099, 1.53),
    (-1.8099, 0.4314, None),
    (3.285, 2.0, 1.53),
    (5.3398, 0.8883, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.6497, None),  # 11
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
