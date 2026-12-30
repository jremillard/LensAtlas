"""Zoom lens, 18 elements, 36.1 to 194 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d32
    1: (2.46, 18.37, 18.28, 48.53),
    2: (21.87, 8.7, 8.54, 73.5),
    3: (36.95, -0.01, 2.17, 89.79),
}


def rows(d5, d13, d19, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (268.4, 1.3, 1.805),  # 1
        (69.1, 7.5, 1.498),
        (-122.2, 0.1, None),
        (49.8, 3.6, 1.84),
        (122.4, d5, None),  # 5
        (101.9, 0.9, 1.903),
        (24.4, 3.4, None),
        (153.4, 4.4, 1.861),
        (-21.9, 0.9, 1.877),
        (88.3, 3.1, None),  # 10
        (-25.5, 0.9, 1.744),
        (38.5, 3.7, 1.861),
        (-591.6, d13, None),
        (-4145.0, 3.8, 1.498),
        (-40.1, 0.1, None),  # 15
        (36.3, 4.1, 1.498),
        (-114.4, 1.5, None),
        (-44.1, 1.0, 1.861),
        (-80.9, d19, None),
        (0.0, 0.8, None),  # 20
        (119.0, 1.3, 1.767),
        (37.3, 4.2, 1.517),
        (-79.6, 0.1, None),
        (36.9, 4.5, 1.62),
        (0.0, 7.0, None),  # 25
        (-96.8, 1.0, 1.773),
        (34.9, 4.2, None),
        (-179.9, 3.4, 1.518),
        (-41.3, 0.1, None),
        (66.8, 8.0, 1.518),  # 30
        (-34.5, 1.0, 1.797),
        (-103.5, d32, None),  # 32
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
