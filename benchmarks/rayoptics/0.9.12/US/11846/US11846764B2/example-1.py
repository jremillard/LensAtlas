"""Zoom lens, 16 elements, 33.612 to 64.079 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d7, d10, d21, d23
    1: (1.818, 17.9, 29.229, 3.282, 14.205),
    2: (20.293, 9.949, 15.892, 4.812, 15.487),
    3: (34.481, 3.572, 1.895, 6.166, 20.318),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -2.0939e-06, -4.0798e-09, -1.5073e-11, -6.8663e-15),
    12: (0.0, 2.9141e-06, -2.8724e-09, -1.6453e-11, 0.0),
    22: (0.0, -4.4947e-06, 1.5426e-08, -5.9265e-11, 9.9749e-14),
    23: (0.0, -6.5436e-06, 1.2698e-08, -9.7184e-11, 1.4562e-13),
}  # fmt: skip


def rows(d2, d7, d10, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (115.171, 8.748, 1.62041),  # 1
        (-956.66, d2, None),
        (882.848, 2.232, 1.66672),
        (33.137, 8.621, None),
        (-141.452, 1.983, 1.69895),  # 5
        (36.415, 6.011, 2.001),
        (136.441, d7, None),
        (191.669, 1.851, 1.48749),
        (46.727, 4.834, 1.84666),
        (222.331, d10, None),  # 10
        (104.983, 4.457, 1.58313),
        (-206.547, 3.513, None),
        (0.0, 6.172, None),
        (-56.422, 1.969, 1.69895),
        (149.044, 8.299, 1.497),  # 15
        (-59.584, 0.197, None),
        (134.537, 9.381, 1.59282),
        (-57.519, 0.197, None),
        (53.262, 2.101, 1.801),
        (25.671, 12.729, 1.59282),  # 20
        (-165.367, d21, None),
        (137.459, 1.707, 1.6935),
        (24.234, d23, None),
        (58.504, 7.7, 2.001),
        (-44.49, 1.602, 1.69895),  # 25
        (25.485, 5.719, 1.762),
        (72.462, 23.376, None),  # 27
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
