"""Projection lens, 10 elements, 1 mm, f/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.7173, 0.0241, 1.7153),  # 1
    (0.4152, 0.0819, 1.497),
    (3.3813, 0.0011, None),
    (0.3881, 0.0766, 1.6985),
    (1.6749, 0.2108, None),  # 5
    (-17.3998, 0.0149, 1.49),
    (0.1875, 0.0932, None),
    (0.248, 0.0353, 1.711),
    (0.8995, 0.0174, None),
    (1.2516, 0.013, 1.7486),  # 10
    (0.2376, 0.0962, None),
    (-0.2148, 0.0167, 1.6156),
    (0.3189, 0.0835, 1.6204),
    (-0.3962, 0.0011, None),
    (1.4757, 0.0663, 1.497),  # 15
    (-0.359, 0.0766, None),
    (0.5152, 0.0431, 1.56),
    (14.8678, 0.1448, None),
    (0.0, 0.223, 1.5163),
    (0.0, -0.000213, None),  # 20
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
