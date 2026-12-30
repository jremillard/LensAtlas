"""Relay lens from a spherical image to a flat sensor, 0.87x. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.27  # no value depends on it
DISTANCE = 1.15  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (4.426, 15.0, 1.883),  # 1
    (-7.763, 0.75, None),
    (-3.999, 4.5, 1.5231),
    (12.498, 1.939, 1.816),
    (-17.146, 2.0, None),  # 5
    (0.0, 2.0, None),
    (5.702, 1.939, 1.6324),
    (-3.508, 4.5, 1.6727),
    (3.999, 0.75, None),
    (12.907, 5.589, 2.0222),  # 10
    (-12.72, 1.0, None),
    (9.999, 1.5, 2.1029),
    (14.723, 4.0, None),  # 13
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
