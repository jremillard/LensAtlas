"""Zoom lens, 17 elements, 30 to 107 mm, f/4.3 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d31, d37
    1: (2.29727, 11.85041, 15.03736, 0.500238),
    2: (12.34224, 6.39808, 19.9821, 0.500371),
    3: (16.45053, 0.86562, 28.80352, 0.500736),
}


def rows(d5, d12, d31, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (125.1574, 2.5, 1.51823),  # 1
        (-84.3301, 0.1, None),
        (28.3895, 1.1, 1.7847),
        (18.9466, 4.4, 1.49782),
        (419.5247, d5, None),  # 5
        (-223.8932, 0.8, 1.741),
        (27.9983, 1.1, None),
        (-41.3655, 0.8, 1.741),
        (12.3312, 2.0, 1.84666),
        (160.764, 1.2, None),  # 10
        (-21.0724, 0.8, 1.741),
        (459.44, d12, None),
        (0.0, 0.42422, None),
        (122.4843, 2.0, 1.5168),
        (-28.4773, 4.54719, None),  # 15
        (27.1989, 2.8, 1.49782),
        (-15.549, 0.8, 1.801),
        (-56.2214, 0.1, None),
        (12.4713, 2.4, 1.51742),
        (-468.0896, 1.7, None),  # 20
        (-438.842, 0.8, 1.84666),
        (28.7077, 1.6, 1.48749),
        (-69.412, 2.6225, None),
        (112.2112, 2.0, 1.80518),
        (-15.9263, 0.5, 1.8044),  # 25
        (15.8839, 1.4, None),
        (0.0, 2.3924, None),
        (24.2073, 2.1, 1.64769),
        (-21.1678, 1.1, None),
        (-9.8464, 1.0, 1.795),  # 30
        (-27.4317, d31, None),
        (0.0, 0.5, 1.5168),
        (0.0, 4.6, None),
        (0.0, 1.87, 1.5168),
        (0.0, 0.3, None),  # 35
        (0.0, 0.7, 1.5168),
        (0.0, d37, None),  # 37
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
