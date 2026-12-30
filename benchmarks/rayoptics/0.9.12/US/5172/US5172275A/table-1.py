"""Relay for a film scanner, sharp for all colors, 1 to 0.728, NA 0.17175 at the film. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 30.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 34.0, 1.5168),  # 1
    (0.0, 49.56, None),
    (0.0, 6.0, 1.5168),
    (0.0, 1.0, None),
    (65.1231, 9.11, 1.58599),  # 5
    (-153.032, 0.9, None),
    (51.9944, 10.43, 1.58599),
    (-67.5236, 4.05, 1.6134),
    (126.886, 0.9, None),
    (29.9767, 8.47, 1.48656),  # 10
    (-161.923, 6.71, 1.68248),
    (17.041, 5.91, None),
    (0.0, 5.91, None),
    (-18.9197, 3.0, 1.6134),
    (45.7245, 9.07, 1.58599),  # 15
    (-28.3964, 0.94, None),
    (-78.6332, 4.0, 1.6134),
    (30.3167, 14.88, 1.58599),
    (-62.5651, 0.98, None),
    (71.93, 11.72, 1.58599),  # 20
    (-56.759, 19.04, None),
    (77.1517, 18.55, 1.54739),
    (-26.8715, 16.87, 1.72),
    (82.2018, 5.0, None),
    (0.0, 8.0, 1.5168),  # 25
    (0.0, 15.0, None),  # 26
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
