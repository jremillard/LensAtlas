"""Relay lens for an electronic camera behind a photographic lens, 6 elements, magnification 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = -14.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (29.5, 4.0, 1.78797),  # 1
    (0.0, 26.0, None),
    (-50.8, 2.0, 1.7495),
    (13.0, 7.0, None),
    (93.3, 5.0, 1.744),  # 5
    (-17.3, 38.3, None),
    (-197.0, 2.0, 1.7552),
    (20.5, 8.0, 1.6228),
    (-35.9, 0.5, None),
    (35.3, 5.0, 1.713),  # 10
    (313.5, 44.42899, None),  # 11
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
out["image_distance"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
