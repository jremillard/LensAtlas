"""Reproduction lens, 9 elements, 50.17 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (23.0, 4.14, 1.80642),  # 1
    (65.589, 0.18, None),
    (14.9, 4.2, 1.62287),
    (62.439, 1.5, 1.74618),
    (10.539, 5.73, None),  # 5
    (0.0, 2.0, 1.81264),
    (-12.0, 0.8, 1.81265),
    (12.0, 2.0, 1.81264),
    (0.0, 7.27, None),
    (-12.074, 1.5, 1.67158),  # 10
    (-41.418, 3.8, 1.74679),
    (-17.0, 0.1, None),
    (-260.0, 4.66, 1.72341),
    (-29.839, 33.46361, None),  # 14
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
