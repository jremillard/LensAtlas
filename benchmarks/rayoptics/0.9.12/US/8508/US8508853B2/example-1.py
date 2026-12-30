"""Projection lens, 5 elements, 1 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (71.84871, 0.011694, 1.08573, -1.85568, 1.4103, 0.0444298, -0.65406, -2.95484, 1.88193, 1.71706, 12.0443, 13.7788, -60.0719, 1.41939, 35.9416),
    2: (-0.96228, 0.037105, 1.62831, -1.18829, -1.55294, 8.85037, 3.70587, -7.86069, -44.4743, -113.249, -152.762, 510.882, 2490.42, 4131.59, -15896.6),
    4: (0.0, 0.0, 0.116671, -1.22219, 3.15742, -1.44243, -6.67673, 12.2751, -5.42113, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 0.0, 0.131549, -0.0197403, -0.780627, 2.35438, 0.692801, -7.69505, 7.38562, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.096, 0.21, 1.491),  # 1
    (0.672, 1.067, None),
    (0.0, 0.693, None),
    (-4.172, 0.341, 1.491),
    (-0.982, 0.714, None),  # 5
    (6.259, 0.358, 1.5891),
    (-1.891, 0.312, None),
    (30.698, 0.071, 1.8052),
    (1.101, 0.441, 1.5891),
    (-5.106, 0.545, None),  # 10
    (0.0, 1.367, 1.5163),
    (0.0, -0.0001994656, None),  # 12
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
