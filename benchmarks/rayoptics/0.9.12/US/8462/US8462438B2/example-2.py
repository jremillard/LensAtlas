"""Projection lens, 7 elements, 1 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, -0.24087, 0.57523, -1.4615, 1.854, 0.056049, -3.2092, 3.6697, -1.2993),
    2: (-1.0, -0.15315, -0.43375, 1.9835, -3.3526, 1.117, 3.4662, -5.7637, 3.4975),
    3: (0.0, 0.0, -2.2059, 0.13574, 1.2002, 1.0753, 0.12712, -0.92291, -1.2333),
    4: (-1.0, 0.0, -2.1855, 0.97954, 1.3798, 1.0836, -0.034419, -1.4543, -0.39121),
    14: (0.0, 0.0, -0.099651, 0.0, -0.15628, 0.0, 0.0094794, 0.0, 0.052511),
    15: (0.0, 0.0, -0.080922, 0.0, -0.20374, 0.0, 0.13115, 0.0, 0.0053633),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.456, 0.15, 1.491),  # 1
    (0.584, 0.39, None),
    (0.843, 0.13, 1.491),
    (0.671, 0.81, None),
    (0.0, 0.66, None),  # 5
    (1.92, 0.33, 1.7015),
    (-4.122, 1.12, None),
    (-1.009, 0.06, 1.8052),
    (3.259, 0.04, None),
    (8.342, 0.4, 1.5163),  # 10
    (-1.07, 0.01, None),
    (2.282, 0.56, 1.4875),
    (-1.87, 0.01, None),
    (1.8, 0.25, 1.491),
    (3.67, 0.54, None),  # 15
    (0.0, 1.54, 1.5163),
    (0.0, -0.001249907, None),  # 17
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
