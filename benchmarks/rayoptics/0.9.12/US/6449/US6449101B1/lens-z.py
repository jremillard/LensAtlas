"""Zoom projection lens with a long back focus, F/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2000.0  # of the object

POSITIONS = {  # d6, d10, d16
    1: (11.1, 12.72, 9.79),
    2: (45.6, 7.13, 16.78),
}


def rows(d6, d10, d16):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (78.82, 9.8, 1.729),  # 1
        (357.96, 3.97, None),
        (99.12, 3.0, 1.804),
        (34.69, 7.49, None),
        (248.24, 2.1, 1.729),  # 5
        (36.32, d6, None),
        (-419.35, 5.94, 1.816),
        (-67.0, 11.68, None),
        (-179.81, 2.1, 1.606),
        (30.91, d10, None),  # 10
        (155.47, 2.1, 1.532),
        (58.75, 1.46, None),
        (114.16, 7.97, 1.75),
        (-53.95, 0.76, None),
        (-44.83, 5.0, 1.439),  # 15
        (-102.68, d16, None),
        (-110.98, 9.5, 1.487),
        (-34.88, 62.0, None),
        (153.82, 10.0, 1.487),
        (-41.91, 0.0, None),  # 20
        (-52.68, 5.23, 1.487),
        (-33.89, 0.0, None),
        (-33.89, 2.1, 1.835),
        (66.61, 0.0, None),
        (66.61, 9.27, 1.487),  # 25
        (-69.05, 0.0, None),
        (101.57, 7.66, 1.487),
        (-76.09, 0.66, None),
        (81.54, 5.62, 1.487),
        (1589.12, 51.55164, None),  # 30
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
out["image_shift"] = focus(lens)
print(json.dumps(out))
