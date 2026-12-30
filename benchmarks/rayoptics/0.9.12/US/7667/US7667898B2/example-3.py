"""Zoom projection lens, 10 elements, 9.8 to 14.7 mm, f/1.77 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.49  # no value depends on it

POSITIONS = {  # d9, d11, d17
    1: (30.55, 13.22, 2.0),
    2: (12.29, 14.69, 8.8),
    3: (2.04, 15.54, 14.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.29378e-05, -5.60851e-08, 1.93182e-10, -1.84428e-13, 0.0),
    4: (-0.25, 1.54285e-06, -1.34652e-07, 4.01388e-10, -6.46708e-13, -6.27281e-16),
    15: (0.0, 2.46775e-05, 5.27706e-08, 2.52924e-10, -9.17664e-13, 0.0),
}  # fmt: skip


def rows(d9, d11, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (40.236, 2.5, 1.84666),  # 1
        (21.563, 4.64, None),
        (26.468, 3.5, 1.525),
        (17.645, 11.59, None),
        (-110.701, 1.3, 1.7725),  # 5
        (25.0, 4.2, 1.80518),
        (34.378, 10.23, None),
        (61.813, 4.0, 1.84666),
        (-308.85, d9, None),
        (45.962, 3.04, 1.834),  # 10
        (-1120.646, d11, None),
        (0.0, 9.03, None),
        (-21.855, 3.5, 1.84666),
        (121.704, 4.2, 1.58913),
        (-31.472, 2.51, None),  # 15
        (188.033, 7.4, 1.497),
        (-20.153, d17, None),
        (41.358, 4.2, 1.48749),
        (-191.688, 5.0, None),
        (0.0, 27.6, 1.5168),  # 20
        (0.0, 3.0, None),  # 21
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
