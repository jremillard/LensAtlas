"""Endoscope relay lens that adds pincushion distortion, NA 0.09, table 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 4.3  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-24.8, 0.98, 1.5343),  # 1
    (8.02, 3.91, 1.7206),
    (-42.6, 25.44, None),
    (34.06, 3.91, 1.6734),
    (-34.06, 0.85, None),  # 5
    (9.065, 2.56, 1.6734),
    (0.0, 3.48, 1.7343),
    (5.855, 2.18, None),
    (-5.855, 3.48, 1.7343),
    (0.0, 2.56, 1.6734),  # 10
    (-9.065, 3.91, None),
    (34.06, 3.91, 1.6743),
    (-34.06, 28.98, None),
    (12.32, 1.17, 1.748),
    (5.11, 3.71, 1.5421),  # 15
    (-146.0, 4.67, None),  # 16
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
