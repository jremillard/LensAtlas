"""Relay for a rigid endoscope with a long lens made of liquid, 1:1, NA 0.0625. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 1.211  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (14.05, 1.0, 1.65222),  # 1
    (0.0, 27.617, 1.40939),
    (0.0, 1.0, 1.65569),
    (5.09, 0.922, 1.64514),
    (-13.987, 0.05, None),  # 5
    (0.0, 0.05, None),
    (13.987, 0.922, 1.64514),
    (-5.09, 1.0, 1.65569),
    (0.0, 27.617, 1.40939),
    (0.0, 1.0, 1.65222),  # 10
    (-14.05, 1.211, None),  # 11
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
