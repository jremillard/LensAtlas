"""Zoom lens, 6 elements, 10 to 40 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d4, d8, d9, d13
    1: (3.25, 40.502, 14.441, 26.881003),
    2: (21.685, 22.068, 13.446, 27.875207),
    3: (36.268, 7.485, 14.81, 26.511859),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.0001093, 9.9836e-07, -1.1537e-08),
    7: (0.0, -1.4236e-05, 5.9404e-07, -5.6849e-09),
    13: (0.0, 0.00011895, -1.4005e-07, 3.068e-08),
}  # fmt: skip


def rows(d4, d8, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (41.4376, 2.0, 1.80518),  # 1
        (24.648, 1.9318, None),
        (26.3554, 9.3025, 1.60729),
        (-139.1914, d4, None),
        (-20.4821, 0.9998, 1.883),  # 5
        (17.3498, 5.0011, None),
        (-32.6825, 2.5008, 1.84666),
        (-15.9197, d8, None),
        (0.0, d9, None),
        (34.7816, 1.0002, 1.84666),  # 10
        (16.4372, 0.5685, None),
        (11.4422, 9.6044, 1.60311),
        (-32.5904, d13, None),  # 13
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
