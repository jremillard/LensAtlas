"""Symmetrical copying lens, 6 elements, magnification 0.5 to 2, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it
DISTANCE = 1.806317  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.188, 0.04, 1.6485),  # 1
    (0.292, 0.004, None),
    (0.18, 0.019, 1.76182),
    (0.136, 0.054, None),
    (0.547, 0.013, 1.51633),  # 5
    (0.663, 0.064, None),
    (-0.663, 0.013, 1.51633),
    (-0.547, 0.054, None),
    (-0.136, 0.019, 1.76182),
    (-0.18, 0.004, None),  # 10
    (-0.292, 0.04, 1.6485),
    (-0.188, 1.806317, None),  # 12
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
