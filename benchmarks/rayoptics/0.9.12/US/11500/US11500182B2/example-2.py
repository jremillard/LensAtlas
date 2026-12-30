"""Wide-angle lens, 5 elements, 1.76 mm, f/2.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.088  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.198276, 0.011249, -0.215004, 0.460664, -0.363833, 0.084883, 0.0),
    2: (0.0, 0.455134, 0.093926, 1.868629, -10.560375, 37.640371, -45.802151, 0.0),
    3: (-96.80463, -0.107547, 0.692716, -15.616812, 103.040539, -358.854999, 477.321032, 0.0),
    4: (4.42124, -0.739839, 1.762464, -7.792844, 23.000245, -40.355988, 26.791611, 0.0),
    5: (0.0, -0.953608, 1.311834, -4.049826, 10.44048, -14.946486, 8.525191, 0.0),
    6: (-4.50605, -0.293012, -0.109564, 0.730042, -0.913554, 0.316668, 0.029463, 0.0),
    7: (99.0, 0.255193, -0.636615, 1.097542, -1.127725, 0.632429, -0.154086, 0.0),
    8: (-0.77609, 0.665143, -1.325737, 2.282118, -2.416037, 1.503664, -0.390997, 0.0),
    9: (0.0, -0.735327, 0.594517, -0.918076, 1.20121, -1.031307, 0.479508, -0.091447),
    10: (-3.66851, -0.273636, 0.204665, -0.111688, 0.039079, -0.008461, 0.001002, -4.9e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1928, 0.3358, 1.661),  # 1
    (1.0894, 0.5433, None),
    (5.437, 0.5946, 1.544),
    (-2.1687, 0.1469, None),
    (1.962, 0.23, 1.661),  # 5
    (1.7246, 0.095, None),
    (13.139, 0.96, 1.544),
    (-0.7166, 0.03, None),
    (1.3223, 0.3539, 1.661),
    (0.5544, 0.362, None),  # 10
    (0.0, 0.21, 1.517),
    (0.0, 0.6372, None),  # 12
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
