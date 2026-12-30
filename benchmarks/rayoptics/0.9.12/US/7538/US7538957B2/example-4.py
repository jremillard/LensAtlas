"""Telephoto lens, 16 elements, 779.9 mm, f/5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 16
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 6.0, 1.51633),  # 1
    (0.0, 1.5, None),
    (202.538, 17.54, 1.43387),
    (-704.267, 17.33, None),
    (149.89, 15.83, 1.43387),  # 5
    (4124.923, 8.0, None),
    (-1173.087, 4.8, 1.816),
    (378.882, 49.4, None),
    (69.074, 12.07, 1.43387),
    (161.842, 0.15, None),  # 10
    (84.635, 5.5, 1.6968),
    (54.469, 93.13, None),
    (330.881, 2.6, 1.84666),
    (-121.723, 1.98, 1.834),
    (71.949, 31.99, None),  # 15
    (0.0, 12.0, None),
    (83.527, 1.4, 1.84666),
    (42.483, 5.3, 1.51742),
    (-98.44, 1.93, None),
    (123.042, 3.87, 1.7495),  # 20
    (-63.148, 1.1, 1.72916),
    (84.43, 2.03, None),
    (-84.492, 1.1, 1.83481),
    (117.356, 1.75, None),
    (135.24, 3.8, 1.6398),  # 25
    (-120.129, 1.1, 1.713),
    (-275.296, 26.41, None),
    (180.067, 7.11, 1.51633),
    (-37.42, 1.0, 1.43875),
    (-1396.987, 9.93, None),  # 30
    (0.0, 2.65, 1.51633),
    (0.0, 119.279625, None),  # 32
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
