"""Wide-angle lens, 5 elements, 2 mm, f/1.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.099  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-99.0, 0.00059912, -6.0334e-06, 2.7935e-08, 3.3796e-11, 0.0, 0.0, 0.0),
    2: (-0.6169, -0.0015323, 3.7943e-06, 7.5651e-06, 1.249e-06, 0.0, 0.0, 0.0),
    3: (6.7597, 0.0046269, -0.00023413, -7.7858e-06, -1.8065e-07, 8.2506e-09, -6.4665e-11, 0.0),
    4: (1.3878, 0.016592, 0.0016839, -0.00080636, 0.00032694, -5.8674e-05, 6.6169e-06, -3.1001e-07),
    6: (4.4684, -0.0021859, -0.00079392, 0.00046212, -0.00027036, 8.3335e-05, -1.3157e-05, 8.0987e-07),
    7: (0.7073, -0.00039551, 3.6198e-05, -3.8357e-05, 8.2957e-06, -8.4803e-07, 2.3037e-08, 9.5226e-10),
    10: (-14.9545, -0.0033723, 0.00013953, -0.00021467, 5.8456e-05, -9.2725e-06, 7.5441e-07, -2.6198e-08),
    11: (-65.0103, -0.0013896, -0.00045518, 7.8302e-05, -1.3412e-05, 1.3096e-06, -6.4807e-08, 1.273e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-20.0, 1.5, 1.53),  # 1
    (3.089, 2.1977, None),
    (-89.9576, 0.7, 1.53),
    (7.971, 1.7033, None),
    (0.0, 0.5402, None),  # 5
    (-9.0533, 1.7049, 1.62),
    (-4.0174, 0.1801, None),
    (8.4206, 2.6939, 1.64),
    (-7.899, 2.0205, None),
    (12.1728, 3.5941, 1.62),  # 10
    (-10.0585, 0.2686, None),
    (0.0, 0.55, 1.52),
    (0.0, 0.05, None),
    (0.0, 0.5, 1.52),
    (0.0, 0.451916, None),  # 15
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
