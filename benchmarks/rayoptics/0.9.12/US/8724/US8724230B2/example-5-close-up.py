"""Endoscope objective, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.055  # no value depends on it
DISTANCE = 3.305  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.33, 1.883),  # 1
    (0.644, 0.376, None),
    (3.038, 1.474, 1.67),
    (-1.172, 0.025, None),
    (0.0, 0.025, None),  # 5
    (0.0, 0.124, None),
    (0.885, 0.248, 1.883),
    (0.766, 0.628, None),
    (3.332, 1.105, 1.729),
    (-1.194, 0.33, 1.923),  # 10
    (-3.244, 0.083, None),
    (0.0, 0.256, 1.494),
    (0.0, 0.556, None),
    (0.0, 0.62, 1.516),
    (0.0, 0.008, 1.51),  # 15
    (0.0, 0.537, 1.504),
    (0.0, 0.0, None),  # 17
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
