"""Zoom lens, 16 elements, 51.3 to 292.8 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d19, d29
    1: (1.91, 96.77, 2.7, 98.15),
    2: (44.41, 43.8, 13.17, 98.15),
    3: (86.91, 1.54, 12.93, 98.15),
}


def rows(d5, d12, d19, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (527.1, 4.0, 1.834),  # 1
        (114.444, 13.21, 1.497),
        (-294.039, 0.2, None),
        (106.635, 8.52, 1.56873),
        (-45000.0, d5, None),  # 5
        (324.033, 2.2, 1.7725),
        (59.094, 5.57, None),
        (-153.555, 2.0, 1.6968),
        (57.763, 6.05, 1.80518),
        (-397.846, 2.21, None),  # 10
        (-75.115, 2.0, 1.6968),
        (-1633.633, d12, None),
        (100.716, 3.69, 1.56873),
        (-152.367, 0.15, None),
        (95.402, 1.7, 1.80518),  # 15
        (41.641, 5.95, 1.48749),
        (-225.502, 0.15, None),
        (78.911, 3.26, 1.56873),
        (-660.382, d19, None),
        (0.0, 4.32, None),  # 20
        (-51.571, 1.5, 1.60311),
        (154.008, 0.2, None),
        (21.617, 2.99, 1.7552),
        (38.57, 1.1, None),
        (90.343, 1.4, 1.713),  # 25
        (22.5, 9.53, None),
        (-625.395, 1.5, 1.6727),
        (38.971, 4.93, 1.58913),
        (-35.315, d29, None),  # 29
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
