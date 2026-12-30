"""Infrared camera lens, 100 mm F/1.1, 56 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (106.07, 12.0, 1.7963),  # 1
    (313.83, 9.1, None),
    (-289.43, 7.0, 1.4329),
    (150.88, 14.1, None),
    (-128.55, 6.5, 1.4329),  # 5
    (130.71, 9.0, None),
    (1886.94, 12.0, 1.7963),
    (-154.77, 0.2, None),
    (111.32, 20.0, 1.7963),
    (0.0, 45.1, None),  # 10
    (146.75, 24.0, 1.7963),
    (-205.99, 6.8, None),
    (-111.58, 7.6, 1.4329),
    (199.37, 14.7, None),
    (0.0, 6.4, 1.4329),  # 15
    (0.0, 6.379097, None),  # 16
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
