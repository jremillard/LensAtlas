"""Viewfinder eyepiece for a single-lens reflex camera, 71 mm, 2 lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.2, 1.49108),  # 1
    (0.0, 2.25, None),
    (0.0, 92.797, 1.5168),
    (0.0, 0.1, None),
    (17.465, 1.0, 1.80518),  # 5
    (11.918, 3.4, None),
    (13.739, 4.7, 1.80411),
    (27.675, 6.8, None),
    (0.0, 1.0, 1.52216),
    (0.0, 20.8, None),  # 10
    (0.0, 0.0, None),  # 11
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["dioptre"] = None  # this program cannot calculate it
print(json.dumps(out))
