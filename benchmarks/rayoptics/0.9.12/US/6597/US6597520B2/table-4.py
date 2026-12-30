"""Panorama lens with two mirrors inside glass, for a 1/2" chip, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.073  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (16.088826, 2.26662, 1.59048),  # 1
    (0.0, 4.912728, 1.59048),
    (13.817131, -4.912728, "mirror"),
    (-4.358388, -3.580382, 1.49176),
    (-19.606938, 3.580382, "mirror"),  # 5
    (-4.358388, 4.912728, 1.59048),
    (13.817131, 0.629899, None),
    (5.115189, 0.75, 1.59048),
    (-7.710574, 0.1, None),
    (1.434568, 0.734555, 1.7432),  # 10
    (-3.10159, 0.28, 1.80518),
    (1.991805, 0.075351, None),
    (0.0, 1.314989, None),
    (-0.722183, 1.295103, 1.49176),
    (-1.841323, 0.213029, None),  # 15
    (0.0, 1.0, 1.5168),
    (0.0, 0.5, None),  # 17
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["image"] = focus(lens)
print(json.dumps(out))
