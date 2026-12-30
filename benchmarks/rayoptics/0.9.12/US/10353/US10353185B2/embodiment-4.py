"""Converter lens, 9 elements, -71.69 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (105.676, 1.0, 1.816),  # 1
    (19.338, 10.47, 1.57501),
    (-44.883, 1.82, None),
    (-41.944, 1.0, 1.755),
    (31.901, 5.93, 1.62606),  # 5
    (-48.054, 9.81, None),
    (-42.612, 1.4, 2.00069),
    (147.729, 9.19, 1.6398),
    (-23.907, 0.25, None),
    (-39.269, 1.2, 1.59282),  # 10
    (53.292, 0.25, None),
    (38.605, 11.66, 1.48749),
    (-27.088, 1.7, 1.59282),
    (-325.325, -97.51425, None),  # 14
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
