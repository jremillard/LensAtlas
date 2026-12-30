"""Projection lens for a micromirror panel, 12 mm, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.6  # no value depends on it
DISTANCE = 858.53  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (111.521, 3.0, 1.84666),  # 1
    (34.388, 15.39, None),
    (-164.587, 7.2, 1.84666),
    (-51.975, 2.5, 1.713),
    (51.975, 7.5, None),  # 5
    (-189.512, 10.0, 1.84666),
    (-53.362, 22.17, None),
    (-211.041, 9.98, 1.63854),
    (-45.545, 40.16, None),
    (0.0, 6.3, None),  # 10
    (-13.167, 2.0, 1.84666),
    (40.975, 6.56, 1.48749),
    (-14.646, 0.3, None),
    (0.0, 5.3, 1.62299),
    (-30.742, 0.3, None),  # 15
    (-200.005, 5.61, 1.64769),
    (-60.877, 0.3, None),
    (159.999, 5.87, 1.71736),
    (-46.522, 10.43, None),
    (0.0, 23.0, 1.51633),  # 20
    (0.0, 2.75, None),
    (0.0, 3.0, 1.51633),
    (0.0, 0.0, None),  # 23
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
out["bf"] = focus(lens)
print(json.dumps(out))
