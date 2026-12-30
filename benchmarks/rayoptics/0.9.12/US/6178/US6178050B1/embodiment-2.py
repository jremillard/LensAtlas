"""Zoom lens, 11 elements, 46.011 to 77.2 mm, f/4 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d15, d21
    1: (1e10, 2.92, 14.35, 20.5),
    2: (1e10, 2.92, 10.06, 31.71),
    3: (1e10, 2.92, 3.2, 61.32),
    4: (2359.4, 2.5, 14.78, 20.5),
    5: (2352.4, 2.5, 10.48, 31.71),
    6: (2329.6, 2.49, 3.63, 61.32),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -3.337e-07, -1.356e-08, 1.375e-10),
    15: (0.0, 1.594e-05, 6.002e-08, -1.551e-10),
    16: (0.0, -1.341e-06, 3.328e-09, -1.816e-12),
}  # fmt: skip


def rows(d9, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (82.971, 2.0, 1.6968),  # 1
        (19.002, 5.83, None),
        (320.023, 2.6, 1.48749),
        (-252.47, 0.66, None),
        (50.527, 3.2, 1.6393),  # 5
        (99.516, 5.47, None),
        (19.328, 3.2, 1.70154),
        (24.845, 5.84, None),
        (0.0, d9, None),
        (27.902, 3.68, 1.51634),  # 10
        (-31.156, 1.4, 1.80518),
        (401.538, 1.86, None),
        (-372.362, 1.2, 1.74147),
        (40.527, 3.03, 1.744),
        (-32.022, d15, None),  # 15
        (-104.574, 3.7, 1.59551),
        (-24.131, 0.66, None),
        (-41.296, 1.6, 1.788),
        (-99.091, 4.91, None),
        (-18.681, 2.0, 1.788),  # 20
        (-93.353, d21, None),  # 21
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
