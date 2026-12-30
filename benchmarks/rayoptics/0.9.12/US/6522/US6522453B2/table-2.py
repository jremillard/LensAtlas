"""Projection lens for a micromirror panel, 12 mm, table 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.6  # no value depends on it
DISTANCE = 858.13  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (107.32, 3.0, 1.84666),  # 1
    (34.013, 15.39, None),
    (-167.325, 7.2, 1.84666),
    (-51.688, 2.5, 1.713),
    (51.688, 7.5, None),  # 5
    (-182.549, 10.0, 1.84666),
    (-53.161, 22.17, None),
    (-201.908, 9.98, 1.63854),
    (-45.267, 40.16, None),
    (0.0, 6.3, None),  # 10
    (-12.96, 2.0, 1.84666),
    (43.49, 6.56, 1.48749),
    (-14.009, 0.3, None),
    (0.0, 5.3, 1.62299),
    (-36.599, 0.3, None),  # 15
    (875.665, 5.61, 1.64769),
    (-56.103, 0.3, None),
    (403.22, 5.87, 1.71736),
    (-46.671, 10.41, None),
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
