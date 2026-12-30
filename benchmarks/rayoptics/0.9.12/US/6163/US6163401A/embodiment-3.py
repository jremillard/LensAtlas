"""Relay lens chain for rigid endoscopes, third embodiment. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it
DISTANCE = 4.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (22.8851, 48.0, 1.6968),  # 1
    (-22.8851, 8.0, None),
    (22.8851, 48.0, 1.6968),
    (-22.8851, 4.0, None),
    (0.0, 4.0, None),  # 5
    (22.8851, 48.0, 1.6968),
    (-22.8851, 8.0, None),
    (22.8851, 48.0, 1.6968),
    (-22.8851, 4.0, None),
    (0.0, 4.0, None),  # 10
    (43.6995, 5.0, 1.883),
    (-6.5907, 1.0, None),
    (-4.8021, 2.0, 1.69895),
    (0.0, 32.0, 1.58913),
    (-7.423, 1.0, 1.78472),  # 15
    (-13.031, 0.5, None),
    (0.0, 0.5, None),
    (13.031, 1.0, 1.78472),
    (7.423, 32.0, 1.58913),
    (0.0, 2.0, 1.69895),  # 20
    (4.8021, 1.0, None),
    (6.5907, 5.0, 1.883),
    (-43.5996, 4.0, None),
    (0.0, 0.0, None),  # 24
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
