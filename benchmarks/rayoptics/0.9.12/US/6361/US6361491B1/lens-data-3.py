"""Endoscope objective, 9 elements, -4.0873 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.2  # no value depends on it
DISTANCE = 29.9  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.5, 1.883),  # 1
    (0.0, 0.2, None),
    (0.0, 2.6, 1.883),
    (0.0, 0.1, None),
    (0.0, 4.56, 1.883),  # 5
    (0.0, 1.25, 1.729),
    (-5.202, 2.8, None),
    (5.202, 1.25, 1.729),
    (0.0, 2.9, 1.883),
    (0.0, 1.0, None),  # 10
    (0.0, 0.03, None),
    (0.0, 3.61, None),
    (7.721, 0.8, 1.883),
    (0.0, 1.84, None),
    (2.024, 1.03, 1.773),  # 15
    (-12.96, 0.3, 1.593),
    (1.009, 1.2, None),
    (1.686, 0.88, 1.773),
    (-4.362, 0.32, 1.648),
    (1.762, 0.11, None),  # 20
    (0.0, 0.03, None),
    (0.0, 0.4, 1.516),
    (0.0, 0.09, None),
    (0.0, 1.2, 1.883),
    (0.0, 0.1, None),  # 25
    (3.567, 1.0, 1.847),
    (1.273, 2.02, 1.729),
    (-5.682, 0.83, None),
    (0.0, 1.6, 1.514),
    (0.0, 0.79, 1.516),  # 30
    (0.0, 0.5, 1.497),
    (0.0, 0.1150376, None),  # 32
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
