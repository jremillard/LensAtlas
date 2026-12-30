"""Zoom lens, 18 elements, 29 to 290.01 mm, f/3.4 to 6.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d23, d26, d33
    1: (2.13, 28.56, 3.08, 8.99, 38.8),
    2: (33.07, 14.03, 4.23, 2.66, 72.42),
    3: (69.57, 2.09, 4.46, 1.1, 91.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 5.4748e-06, -3.7507e-09, 2.2344e-12, 7.6798e-14),
    31: (0.0, -4.4553e-05, 5.0534e-09, -6.2677e-10, 3.154e-12),
}  # fmt: skip


def rows(d6, d15, d23, d26, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (96.838, 1.85, 1.80518),  # 1
        (63.737, 0.65, None),
        (65.276, 7.53, 1.497),
        (284.82, 0.2, None),
        (76.237, 6.83, 1.60311),  # 5
        (537.185, d6, None),
        (289.3, 0.1, 1.527),
        (153.0, 1.0, 1.83481),
        (19.429, 6.55, None),
        (-48.068, 0.9, 1.804),  # 10
        (81.414, 0.24, None),
        (39.545, 5.43, 1.84666),
        (-39.545, 1.18, None),
        (-25.736, 0.9, 1.816),
        (-277.688, d15, None),  # 15
        (0.0, 0.7, None),
        (23.932, 5.3, 1.497),
        (-98.408, 0.1, None),
        (54.826, 2.69, 1.713),
        (-298.996, 0.1, None),  # 20
        (35.144, 4.86, 1.48749),
        (-35.144, 0.9, 1.80518),
        (80.938, d23, None),
        (-31.703, 2.7, 1.80518),
        (-17.896, 0.9, 1.804),  # 25
        (-96.812, d26, None),
        (36.657, 2.9, 1.48749),
        (-371.449, 0.1, None),
        (84.167, 2.95, 1.58144),
        (-48.824, 0.77, None),  # 30
        (-92.951, 0.4, 1.527),
        (-42.595, 0.9, 1.83481),
        (52.699, d33, None),  # 33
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
