"""Relay lens chain for rigid endoscopes, sixth embodiment. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 1.0  # no value depends on it
DISTANCE = 2.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (11.942, 26.01, 1.62004),  # 1
    (0.0, 2.3343, None),
    (18.2085, 3.0, 1.883),
    (-18.2085, 2.3343, None),
    (0.0, 26.01, 1.62004),  # 5
    (-11.942, 2.0, None),
    (0.0, 2.0, None),
    (11.942, 26.01, 1.62004),
    (0.0, 2.3343, None),
    (18.2085, 3.0, 1.883),  # 10
    (-18.2085, 2.3343, None),
    (0.0, 26.01, 1.62004),
    (-11.942, 2.0, None),
    (0.0, 2.0, None),
    (11.942, 26.01, 1.62004),  # 15
    (0.0, 2.3343, None),
    (18.2085, 3.0, 1.883),
    (-18.2085, 2.3343, None),
    (0.0, 26.01, 1.62004),
    (-11.942, 2.0, None),  # 20
    (0.0, 2.0, None),
    (11.942, 26.01, 1.62004),
    (0.0, 2.3343, None),
    (18.2085, 3.0, 1.883),
    (-18.2085, 2.3343, None),  # 25
    (0.0, 26.01, 1.62004),
    (-11.942, 2.0, None),
    (0.0, 2.0, None),
    (11.942, 26.01, 1.62004),
    (0.0, 2.5, 1.6968),  # 30
    (-3.0905, 1.0, 1.80518),
    (-9.8439, 1.1288, None),
    (0.0, 1.1288, None),
    (9.8439, 1.0, 1.80518),
    (3.0905, 2.5, 1.6968),  # 35
    (0.0, 26.01, 1.62004),
    (-11.942, 2.0, None),
    (0.0, 0.0, None),  # 38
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
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
