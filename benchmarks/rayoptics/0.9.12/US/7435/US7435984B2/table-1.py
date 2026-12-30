"""Alignment microscope for an exposure machine in vacuum, 27x. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 820.0  # nm
STOP = 5
EPD = 0.48  # no value depends on it
DISTANCE = 97.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 63.35, 1.509926),  # 1
    (0.0, 50.0, None),
    (0.0, 5.5, 1.689068),
    (-132.1073, 191.6043, None),
    (0.0, 38.3957, None),  # 5
    (107.17, 5.0, 1.629724),
    (-69.3428, 2.1, None),
    (-29.3717, 3.0, 1.481913),
    (54.9626, 3.3, None),
    (127.758, 5.0, 1.731674),  # 10
    (-31.1992, 3.0, None),
    (-38.0253, 1.5, 1.509897),
    (101.8728, 4.5, None),
    (0.0, 5.0, 1.509926),
    (0.0, 3.0, None),  # 15
    (0.0, 10.0, 1.509926),
    (0.0, 337.2491, None),
    (0.0, 13.9081, None),
    (0.0, 4.0, 1.731674),
    (-24.5481, 1.7, None),  # 20
    (50.7748, 2.5, 1.481913),
    (48.7204, 5.0, None),
    (16.5623, 5.0, 1.481913),
    (-889.4372, 7.0, None),
    (0.0, 264.6794, None),  # 25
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
out["bf"] = focus(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
