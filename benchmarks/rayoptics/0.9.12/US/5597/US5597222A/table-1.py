"""Relay lens at magnification 1 for a projector with three liquid crystal panels. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 30.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 55.0, 1.517),  # 1
    (0.0, 32.2803, None),
    (119.0363, 20.0, 1.713),
    (-86.9036, 7.1797, None),
    (-58.2382, 10.0, 1.648),  # 5
    (89.418, 33.14, None),
    (-663.4999, 23.5, 1.713),
    (-66.8152, 1.0, None),
    (85.3654, 15.0, 1.713),
    (162.9981, 19.4, None),  # 10
    (-106.1404, 7.0, 1.689),
    (848.8993, 70.0, None),
    (0.0, 70.0, None),
    (-848.8993, 7.0, 1.689),
    (106.1404, 19.4, None),  # 15
    (-162.9981, 15.0, 1.713),
    (-85.3654, 1.0, None),
    (66.8152, 23.5, 1.713),
    (663.4999, 33.14, None),
    (-89.418, 10.0, 1.648),  # 20
    (58.2382, 7.1797, None),
    (86.9036, 20.0, 1.713),
    (-119.0363, 32.2803, None),
    (0.0, 55.0, 1.517),
    (0.0, 30.0, None),  # 25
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
