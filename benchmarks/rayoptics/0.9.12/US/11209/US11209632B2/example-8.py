"""Projection lens, 7 elements, 30.6 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-47.538, 2.38, 1.51633),  # 1
    (-27.623, 0.3, None),
    (20.35, 4.79, 1.717),
    (-183.0, 0.85, None),
    (-46.369, 3.8, 1.57501),  # 5
    (10.518, 4.4, None),
    (-11.419, 8.38, 1.8061),
    (-17.099, 0.3, None),
    (0.0, 0.3, None),
    (24.688, 6.16, 1.497),  # 10
    (-40.37, 4.55, None),
    (38.55, 3.4, 1.71736),
    (16.161, 0.65, None),
    (20.43, 7.58, 1.497),
    (-42.04, 1.47, None),  # 15
    (0.0, 20.0, 1.58913),
    (0.0, 6.0, None),
    (0.0, 1.1, 1.51823),
    (0.0, 3.95, None),
    (0.0, 0.0, None),  # 20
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
