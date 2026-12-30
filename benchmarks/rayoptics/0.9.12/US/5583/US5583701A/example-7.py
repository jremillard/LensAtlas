"""Zoom lens, 17 elements, 35.8 to 131.502 mm, f/2.85 to 3.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d23, d31, d35
    1: (1.35, 19.1, 14.84, 3.516, 48.13061),
    2: (8.845, 9.002, 6.159, 27.507, 48.129013),
    3: (20.031, 0.95, 1.2, 41.517, 48.132242),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -2.669e-07, 1.1314e-09, -2.2699e-11, 3.0831e-14),
    27: (0.0, 4.4044e-06, 6.7265e-09, 1.2711e-12, -6.084e-15),
    31: (0.0, 8.4675e-06, 1.1036e-08, -7.8747e-12, 1.1181e-13),
}  # fmt: skip


def rows(d6, d16, d23, d31, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (426.2965, 1.7, 1.84666),  # 1
        (57.4115, 1.1687, None),
        (60.0578, 9.85, 1.7352),
        (-154.5275, 0.11, None),
        (42.0612, 6.95, 1.497),  # 5
        (288.4817, d6, None),
        (-5606.3662, 1.5, 1.7859),
        (24.7855, 5.0593, None),
        (-85.1616, 1.4, 1.7725),
        (47.6182, 0.1, None),  # 10
        (36.6708, 4.35, 1.84666),
        (-191.0949, 1.752, None),
        (-44.129, 1.3, 1.713),
        (39.9894, 0.45, None),
        (43.1775, 3.45, 1.7552),  # 15
        (412.8559, d16, None),
        (0.0, 1.0, None),
        (66.72, 3.5, 1.741),
        (-152.9371, 0.1, None),
        (43.8331, 4.65, 1.691),  # 20
        (-146.794, 1.323, None),
        (-56.9974, 1.6, 1.8061),
        (62.6732, d23, None),
        (33.4907, 3.35, 1.741),
        (79.165, 1.05, None),  # 25
        (588.8622, 1.6, 1.84666),
        (257.3659, 0.1, None),
        (63.1372, 5.5, 1.744),
        (-52.6101, 0.1, None),
        (107.3266, 1.55, 1.7552),  # 30
        (28.9435, d31, None),
        (114.1833, 4.0, 1.48749),
        (-233.9656, 1.6674, None),
        (-68.8618, 2.15, 1.84666),
        (-97.854, d35, None),  # 35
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
