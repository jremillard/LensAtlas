"""Zoom projection lens with light entering at the stop, 77-55 mm, F/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it
DISTANCE = 3000.0  # of the object

POSITIONS = {  # d6, d13, d18
    1: (6.75, 17.0, 4.0),
    2: (48.68, 4.76, 5.0),
}


def rows(d6, d13, d18):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (154.1673, 4.0, 1.6968),  # 1
        (67.1944, 13.0, None),
        (234.1997, 4.0, 1.6968),
        (105.23, 19.0, None),
        (-82.316, 9.0, 1.70055),  # 5
        (-85.6898, d6, None),
        (-80.9363, 4.0, 1.84666),
        (-499.478, 10.0, 1.62041),
        (-84.7652, 0.3, None),
        (174.3083, 12.0, 1.6968),  # 10
        (-147.1164, 0.3, None),
        (73.798, 10.0, 1.6968),
        (332.9881, d13, None),
        (-284.6594, 6.0, 1.51823),
        (130.8368, 3.0, None),  # 15
        (55.6344, 8.0, 1.77551),
        (-503.289, 3.0, 1.5168),
        (37.5399, d18, None),
        (0.0, 40.0, None),
        (-34.7289, 4.0, 1.80518),  # 20
        (100.3798, 16.0, 1.62041),
        (-49.8925, 0.3, None),
        (394.3544, 9.0, 1.62041),
        (-107.4446, 0.3, None),
        (76.4736, 10.0, 1.62041),  # 25
        (0.0, 39.2, 1.5168),
        (0.0, 13.57, None),  # 27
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["bf_2"] = focus(lens)
print(json.dumps(out))
