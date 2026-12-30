"""Wide-angle projection lens with room for a mirror, 88.7 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15
    1: (-1.2527, 0.028308, 0.014583, -0.00064634, -0.0018399, 2.4625e-05, 0.00017016, 8.5114e-07, -9.6796e-06, -4.251e-07, 4.4194e-07, -1.3006e-08, -4.1218e-10, -6.2903e-10),
    2: (-0.2536, 0.025741, 0.012802, 0.00015704, -0.0013729, -9.5267e-05, 4.9038e-05, 2.7249e-06, 4.4676e-06, 1.8967e-06, -1.0212e-06, -3.3047e-09, -3.8342e-09, 5.5853e-09),
    10: (0.0, 0.0, -0.036841, 0.025504, -0.022122, -0.002764, 0.0074822, 0.0050979, -0.002236, -0.01248, 0.00068003, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, -0.0052522, -0.019401, 0.019781, -0.0019728, -0.0064098, -0.0014096, 0.00044291, -0.0041144, -0.00032142, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.6124, 0.5923, 1.491),  # 1
    (-10.0362, 1.6154, None),
    (-40.3969, 0.2154, 1.70565),
    (2.1799, 5.3452, None),
    (0.0, 0.7853, None),  # 5
    (0.0, 1.1532, None),
    (0.0, 0.2154, None),
    (3.2913, 0.6958, 1.84666),
    (-106.8393, 1.1658, None),
    (-2.2285, 0.2692, 1.491),  # 10
    (-1.9291, 0.0217, None),
    (-4.004, 0.1077, 1.80901),
    (2.0027, 0.8249, 1.48749),
    (-3.1332, 0.0215, None),
    (2.8659, 1.0048, 1.497),  # 15
    (-2.3678, 0.1292, 1.68167),
    (-4.6633, 0.8615, None),
    (0.0, 3.1513, 1.51633),
    (0.0, 0.0, None),  # 19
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
