"""Zoom lens for an underwater camera, 10 elements, 20.6 to 34 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d11, d21, d23
    1: (7.379, 33.8201, 1.0, 38.7614),
    2: (18.2817, 16.7588, 7.1585, 38.7614),
    3: (22.9688, 4.5022, 14.7278, 38.7615),
}


def rows(d3, d11, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.0, 1.33306),  # 1
        (126.395, 12.0, 1.5168),
        (129.21, d3, None),
        (140.323, 5.0, 1.6228),
        (259.688, 0.4, None),  # 5
        (47.719, 2.0, 1.79668),
        (26.4, 13.0, None),
        (440.0, 2.0, 1.79668),
        (30.502, 7.0, None),
        (34.225, 5.0, 1.72825),  # 10
        (73.604, d11, None),
        (41.123, 6.0, 1.66755),
        (-78.69, 2.2, None),
        (35.572, 6.0, 1.67003),
        (91.533, 1.9, None),  # 15
        (-30.918, 7.0, 1.86074),
        (44.644, 1.6, None),
        (-70.783, 4.0, 1.744),
        (-32.346, 0.3, None),
        (240.02, 4.2, 1.76684),  # 20
        (-34.785, d21, None),
        (0.0, 1.0, 1.5168),
        (0.0, d23, None),  # 23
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
