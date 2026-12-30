"""Zoom lens, 16 elements, 51.3 to 292.8 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d19, d29
    1: (1.64, 96.97, 2.7, 98.96),
    2: (44.14, 43.99, 13.17, 98.96),
    3: (86.64, 1.73, 12.93, 98.96),
}


def rows(d5, d12, d19, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (544.953, 4.0, 1.834),  # 1
        (114.136, 13.17, 1.497),
        (-288.85, 0.2, None),
        (106.829, 8.54, 1.56873),
        (-8731.945, d5, None),  # 5
        (428.922, 2.2, 1.7725),
        (60.279, 5.04, None),
        (-213.914, 2.0, 1.713),
        (51.823, 6.22, 1.80518),
        (-778.386, 2.49, None),  # 10
        (-73.697, 2.0, 1.6968),
        (-846.906, d12, None),
        (99.436, 3.72, 1.56873),
        (-151.646, 0.15, None),
        (93.467, 1.7, 1.80518),  # 15
        (41.434, 6.06, 1.48749),
        (-190.628, 0.15, None),
        (77.335, 3.05, 1.56873),
        (-8794.965, d19, None),
        (0.0, 4.29, None),  # 20
        (-50.443, 1.5, 1.60311),
        (153.228, 0.2, None),
        (21.649, 2.99, 1.7552),
        (38.504, 1.01, None),
        (93.36, 1.4, 1.6968),  # 25
        (22.509, 9.03, None),
        (-492.983, 1.5, 1.6727),
        (38.003, 4.98, 1.58913),
        (-34.457, d29, None),  # 29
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
