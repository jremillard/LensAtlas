"""Relay for a film scanner, sharp for all colors, 1 to 0.728, NA 0.14935 at the film. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it
DISTANCE = 30.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 29.05, 1.5168),  # 1
    (0.0, 32.83, None),
    (0.0, 4.0, 1.5168),
    (0.0, 6.0, None),
    (-60.5627, 15.0, 1.88067),  # 5
    (115.8846, 1.0, None),
    (107.9397, 10.96, 1.58599),
    (-65.7726, 1.0, None),
    (138.931, 12.32, 1.58599),
    (-138.931, 1.0, None),  # 10
    (73.2334, 6.92, 1.58599),
    (311.9358, 5.55, None),
    (35.4585, 10.09, 1.48656),
    (-94.9292, 1.01, None),
    (-90.9826, 5.62, 1.55836),  # 15
    (26.5409, 4.61, None),
    (0.0, 4.4, None),
    (-28.514, 7.96, 1.55836),
    (82.3597, 1.5, None),
    (90.7535, 10.05, 1.48656),  # 20
    (-38.2278, 5.06, None),
    (875.9562, 7.18, 1.58599),
    (-87.3401, 1.0, None),
    (74.7287, 8.07, 1.58599),
    (-268.6047, 1.0, None),  # 25
    (41.0706, 9.59, 1.58599),
    (-203.6064, 1.0, None),
    (-256.9018, 11.36, 1.88067),
    (29.0914, 6.0, None),
    (0.0, 4.0, 1.5168),  # 30
    (0.0, 44.884, None),  # 31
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
