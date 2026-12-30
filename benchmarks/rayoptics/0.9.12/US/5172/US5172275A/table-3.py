"""Relay for a film scanner, sharp for all colors, 1 to 0.728, NA 0.14935 at the film. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it
DISTANCE = 30.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 29.05, 1.5168),  # 1
    (0.0, 45.92, None),
    (0.0, 4.0, 1.5168),
    (0.0, 6.0, None),
    (-42.221, 9.93, 1.788),  # 5
    (59.9993, 11.11, 1.58599),
    (-58.3798, 0.5, None),
    (62.1033, 10.2, 1.58599),
    (-79.8413, 0.53, None),
    (73.2211, 5.4, 1.58599),  # 10
    (141.494, 0.5, None),
    (31.2365, 9.98, 1.48656),
    (-137.29, 6.33, 1.734),
    (25.2015, 5.16, None),
    (0.0, 5.16, None),  # 15
    (-25.2015, 6.33, 1.734),
    (137.29, 9.98, 1.48656),
    (-31.2365, 0.5, None),
    (-1117.0, 5.73, 1.58599),
    (-92.1109, 0.5, None),  # 20
    (58.8936, 9.64, 1.58599),
    (-79.8413, 4.85, None),
    (50.6343, 10.71, 1.58599),
    (-48.0574, 15.0, 1.788),
    (32.2625, 6.0, None),  # 25
    (0.0, 4.0, 1.5168),
    (0.0, 46.98, None),  # 27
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
out["m"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
