"""Telephoto projection zoom 140.7 to 197.4 mm, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 17000.0  # of the object

POSITIONS = {  # d6, d9, d13, d15, d17, d24, d28, d32
    1: (2.33, 7.94, 48.25, 45.35, 1.0, 34.02, 0.8, 31.12),
    2: (2.33, 17.74, 38.81, 1.57, 21.12, 17.02, 41.11, 31.12),
}


def rows(d6, d9, d13, d15, d17, d24, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (284.75, 6.03, 1.8467),  # 1
        (5742.25, 20.0, None),
        (78.78, 12.16, 1.4875),
        (561.47, 0.2, None),
        (82.44, 7.4, 1.4875),  # 5
        (170.06, d6, None),
        (151.85, 6.49, 1.4875),
        (994.95, 3.0, 1.6477),
        (66.94, d9, None),
        (-1210.71, 2.9, 1.62),  # 10
        (62.13, 7.28, None),
        (-194.95, 2.4, 1.62),
        (117.7, d13, None),
        (131.84, 6.34, 1.8467),
        (947.72, d15, None),  # 15
        (550.08, 4.52, 1.6584),
        (-424.05, d17, None),
        (217.02, 7.33, 1.497),
        (-207.64, 0.2, None),
        (109.03, 12.5, 1.497),  # 20
        (-96.89, 2.5, 1.6889),
        (64.64, 2.87, None),
        (65.3, 7.93, 1.744),
        (217.98, d24, None),
        (-216.54, 3.2, 1.6727),  # 25
        (101.09, 17.16, None),
        (-345.92, 4.76, 1.6584),
        (-118.62, d28, None),
        (89.15, 6.59, 1.8467),
        (458.7, 5.0, None),  # 30
        (0.0, 40.0, 1.5168),
        (0.0, d32, None),  # 32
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
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
print(json.dumps(out))
