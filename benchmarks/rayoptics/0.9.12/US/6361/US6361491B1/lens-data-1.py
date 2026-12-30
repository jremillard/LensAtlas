"""Endoscope objective, 9 elements, -1.493 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.075  # no value depends on it
DISTANCE = 11.7  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.5, 1.516),  # 1
    (0.0, 0.03, None),
    (0.0, 1.12, 1.835),
    (-2.297, 0.54, None),
    (2.297, 1.12, 1.835),  # 5
    (0.0, 0.74, None),
    (0.0, 0.03, None),
    (0.0, 3.61, None),
    (7.721, 0.8, 1.883),
    (0.0, 1.84, None),  # 10
    (2.024, 1.03, 1.773),
    (-12.96, 0.3, 1.593),
    (1.009, 1.2, None),
    (1.686, 0.88, 1.773),
    (-4.362, 0.32, 1.648),  # 15
    (1.762, 0.11, None),
    (0.0, 0.03, None),
    (0.0, 0.5, 1.516),
    (0.0, 0.09, None),
    (0.0, 1.2, 1.883),  # 20
    (0.0, 0.1, None),
    (3.625, 1.1, 1.847),
    (1.322, 1.92, 1.729),
    (-5.682, 0.83, None),
    (0.0, 1.6, 1.514),  # 25
    (0.0, 0.79, 1.516),
    (0.0, 0.5, 1.497),
    (0.0, 0.1439353, None),  # 28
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
out["img"] = focus(lens)
print(json.dumps(out))
