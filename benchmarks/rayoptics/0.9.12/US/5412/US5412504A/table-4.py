"""Objective of a disposable endoscope, seven plastic lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 0.18  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.1, 1.492),  # 1
    (2.1, 0.95, None),
    (0.0, 1.0, 1.492),
    (2.0, 1.0052, None),
    (-4.1706, 2.5971, 1.492),  # 5
    (-2.6324, 9.9876, None),
    (16.0841, 2.5, 1.492),
    (-2.8165, 1.0, 1.59),
    (-8.2942, 0.5241, None),
    (2.9956, 2.4989, 1.492),  # 10
    (2.0, 9.935, None),
    (8.1271, 2.25, 1.492),
    (-5.2001, 1.0, 1.59),
    (-22.3952, 4.0857, None),  # 14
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
