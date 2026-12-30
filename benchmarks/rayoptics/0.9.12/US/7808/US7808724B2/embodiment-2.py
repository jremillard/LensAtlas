"""Telecentric camera lens for fluorescence, magnification 0.1, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 488.0  # nm
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = 1260.628  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 22.23, None),  # 1
    (0.0, 9.779, 1.64906),
    (-578.31, 15.0, None),
    (0.0, 4.0, 1.46301),
    (0.0, 15.0, None),  # 5
    (107.98, 17.502, 1.65684),
    (-107.98, 9.0, 1.77425),
    (0.0, 140.095, None),
    (24.25, 11.195, 1.76779),
    (0.0, 3.5, 1.74599),  # 10
    (20.31, 6.5, None),
    (0.0, 0.76, 1.52978),
    (0.0, 0.94, None),  # 13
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
out["image"] = focus(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
