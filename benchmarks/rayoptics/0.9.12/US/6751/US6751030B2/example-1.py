"""Zoom lens, 9 elements, 7.47 to 36.29 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.37  # no value depends on it

POSITIONS = {  # d2, d8, d16, d18, d20
    1: (1.2, 37.1, 4.06, 2.0, 6.407745),
    2: (10.92, 15.13, 7.91, 4.36, 6.410154),
    3: (18.54, 3.55, 22.43, 4.91, 6.411713),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.616, -0.0001849, -1.558e-06, -2.399e-08),
    17: (0.3407, -1.954e-06, 9.748e-08, -3.041e-09),
}  # fmt: skip


def rows(d2, d8, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (35.389, 5.5, 1.51633),  # 1
        (-528.126, d2, None),
        (71.708, 1.3, 1.804),
        (11.296, 5.5, None),
        (-73.005, 1.0, 1.7725),  # 5
        (27.283, 1.7, None),
        (21.795, 2.8, 1.84666),
        (103.969, d8, None),
        (0.0, 0.8, None),
        (9.786, 2.8, 1.72916),  # 10
        (54.605, 0.3, None),
        (12.273, 2.4, 1.6935),
        (25.204, 0.7, 1.84666),
        (7.182, 2.2, None),
        (-81.57, 1.4, 1.51633),  # 15
        (-24.163, d16, None),
        (28.0, 2.0, 1.8061),
        (-1242.352, d18, None),
        (0.0, 4.0, 1.5168),
        (0.0, d20, None),  # 20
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
