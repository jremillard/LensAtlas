"""Zoom lens, 4 elements, 23.2 to 65.8 mm, f/5.65 to 9.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9
    1: (2.071, 4.1, 8.997989),
    2: (4.58, 1.536, 24.826298),
    3: (5.492, 0.5, 41.784374),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.0011410562, -6.4969863e-05, 1.1385039e-05, -1.7948192e-06, 8.7366773e-08),
    7: (0.0, 0.00065012332, -8.3420723e-05, 2.8329801e-06, -2.744989e-08, -1.7990462e-09),
    8: (0.479, 0.00098528827, -7.8199969e-05, 4.5004261e-06, -1.4439033e-07, 2.3949823e-09),
    9: (0.0, -0.0005208435, 6.3508909e-06, -3.5839484e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d7, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-16.065, 0.8, 1.84666),  # 1
        (-27.972, 0.1, None),
        (7.315, 3.5, 1.51742),
        (15.617, d4, None),
        (0.0, 0.3, None),  # 5
        (90.621, 5.5, 1.48749),
        (-6.504, d7, None),
        (-6.899, 1.092, 1.48749),
        (20.059, d9, None),  # 9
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
