"""Relay module of a disposable endoscope, all plastic, no rods, 1:1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 3.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-58.7719, 1.0, 1.59501),  # 1
    (-25.2978, 26.63402, None),
    (36.8239, 2.0, 1.493795),
    (-9.2329, 0.1, None),
    (-8.9663, 1.0, 1.590081),  # 5
    (-19.1574, 35.91516, None),
    (19.1574, 1.0, 1.590081),
    (8.9663, 0.1, None),
    (9.2329, 2.0, 1.493795),
    (-36.8239, 26.63402, None),  # 10
    (25.2978, 1.0, 1.59501),
    (58.7719, 3.0, None),  # 12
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
