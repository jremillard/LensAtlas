"""Reproduction lens, 6 elements, 37.73 mm, f/5.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (15.228, 4.6, 1.6968),  # 1
    (22.436, 0.69, None),
    (-34.673, 3.0, 1.76182),
    (104.232, 0.3, None),
    (0.0, 1.0, None),  # 5
    (23.426, 5.33, 1.7725),
    (-19.261, 0.44, None),
    (-11.557, 4.44, 1.74077),
    (-13.679, 5.69, None),
    (-14.058, 1.5, 1.60342),  # 10
    (-19.517, 1.76, None),
    (-10.343, 1.8, 1.61293),
    (-20.413, 2.3, None),
    (0.0, 1.0, 1.51633),
    (0.0, 1.3, None),  # 15
    (0.0, 0.7, 1.51633),
    (0.0, 17.581044, None),  # 17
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
