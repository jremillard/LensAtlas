"""Zoom lens, 17 elements, 16.53 to 33.91 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.83  # no value depends on it

POSITIONS = {  # d9, d16, d23, d31
    1: (26.31, 0.11, 9.55, 38.536689),
    2: (10.54, 5.32, 5.53, 45.472961),
    3: (1.51, 10.67, 0.18, 55.248722),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.58712e-05, -2.57625e-08, 3.5836e-11, -2.95313e-14, 1.04808e-17),
    2: (0.0, -3.16508e-07, -8.41156e-09, 1.60037e-11, -1.35104e-14, 0.0),
    5: (0.0, 1.79467e-05, 4.22926e-10, -1.14111e-10, 2.92671e-13, -3.20951e-16),
    31: (0.0, 6.8669e-06, -2.39168e-10, 2.48158e-11, 1.00078e-13, -5.30814e-16),
}  # fmt: skip


def rows(d9, d16, d23, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (302.188, 2.4, 1.772499),  # 1
        (21.853, 9.23, None),
        (180.071, 1.6, 1.772499),
        (35.664, 0.16, 1.5164),
        (45.853, 5.54, None),  # 5
        (-87.571, 1.6, 1.43875),
        (76.295, 0.15, None),
        (41.899, 4.5, 1.7495),
        (286.166, d9, None),
        (53.724, 1.0, 1.805181),  # 10
        (24.402, 5.4, 1.54072),
        (-374.414, 0.15, None),
        (99.769, 2.55, 1.772499),
        (-202.964, 4.58, None),
        (59.805, 3.8, 1.622992),  # 15
        (-81.518, d16, None),
        (0.0, 1.9, None),
        (-110.315, 1.4, 1.882997),
        (97.902, 2.4, None),
        (-38.618, 1.1, 1.762001),  # 20
        (23.009, 5.5, 1.84666),
        (-83.804, 1.23, None),
        (0.0, d23, None),
        (32.726, 8.5, 1.496999),
        (-21.203, 1.2, 1.84666),  # 25
        (-33.378, 0.2, None),
        (567.032, 1.2, 1.834),
        (20.909, 6.95, 1.496999),
        (-107.978, 0.2, None),
        (208.203, 2.9, 1.6779),  # 30
        (-123.589, d31, None),  # 31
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
