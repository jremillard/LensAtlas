"""Wide-angle zoom lens for projection television, wide-angle end, 11 elements, f/2.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.488, 0.188, 1.65844),  # 1
    (12.189, 0.039, None),
    (1.513, 0.109, 1.62041),
    (0.596, 0.19, None),
    (-3.311, 0.05, 1.51454),  # 5
    (0.581, 0.101, None),
    (0.661, 0.151, 1.84666),
    (0.957, 0.497, None),
    (1.317, 0.121, 1.84666),
    (4.036, 0.214, None),  # 10
    (4.825, 0.199, 1.741),
    (-0.447, 0.078, 1.84666),
    (-1.275, 0.08, None),
    (-2.313, 0.047, 1.48749),
    (4.028, 0.332, None),  # 15
    (8.383, 0.059, 1.80518),
    (1.306, 0.194, None),
    (9.368, 0.112, 1.713),
    (-2.214, 0.004, None),
    (1.801, 0.206, 1.72342),  # 20
    (-2.544, 0.137, None),
    (0.0, 0.899, 1.51633),
    (0.0, 0.4494031, None),  # 23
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
