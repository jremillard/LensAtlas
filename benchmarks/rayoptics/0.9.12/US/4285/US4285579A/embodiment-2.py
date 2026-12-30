"""Symmetric copying lens with four lenses, F/5, f = 204 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 388.7442  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (68.0299, 11.628, 1.6935),  # 1
    (-193.696, 3.978, None),
    (-98.8849, 2.9988, 1.58144),
    (91.0962, 3.4578, None),
    (0.0, 3.4578, None),  # 5
    (-91.0962, 2.9988, 1.58144),
    (98.8849, 3.978, None),
    (193.696, 11.628, 1.6935),
    (-68.0299, 388.7438, None),  # 9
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
out["lens_1"] = None  # this program cannot calculate it
out["lens_2"] = None  # this program cannot calculate it
print(json.dumps(out))
