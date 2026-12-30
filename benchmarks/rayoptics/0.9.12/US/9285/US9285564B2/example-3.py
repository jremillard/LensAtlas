"""Projection lens, 6 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 1.994, -2.7765, 1.7066, 0.2464, -0.87277, -0.36867, 1.1078),
    2: (0.0, 2.553, -2.3843, 1.5331, 3.0269, 2.0982, 0.11223, -2.7085),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-59.684, 0.25, 1.491),  # 1
    (0.899, 0.07, None),
    (0.713, 0.54, 1.8467),
    (1.084, 0.08, None),
    (0.0, 0.14, None),  # 5
    (-0.754, 0.32, 1.8467),
    (2.068, 0.39, 1.744),
    (-0.943, 0.01, None),
    (4.951, 0.23, 1.623),
    (-1.959, 0.01, None),  # 10
    (1.546, 0.24, 1.623),
    (0.0, 0.19, None),
    (0.0, 1.49, 1.8467),
    (0.0, 0.08, 1.5163),
    (0.0, 0.004339862, None),  # 15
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
