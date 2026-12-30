"""Reproduction lens, 7 elements, 100 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (88.445, 12.58, 1.6935),  # 1
    (393.78, 0.13, None),
    (47.949, 18.25, 1.6935),
    (512.3, 7.08, 1.62588),
    (27.407, 34.23, None),  # 5
    (-28.041, 9.3, 1.69895),
    (245.39, 12.6, 1.6935),
    (-45.079, 0.2, None),
    (-494.74, 7.38, 1.6935),
    (-76.798, 0.17, None),  # 10
    (186.2, 10.0, 1.6935),
    (-184.06, 26.35, None),
    (0.0, 15.17, 1.51633),
    (0.0, 25.7997, None),  # 14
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
print(json.dumps(out))
