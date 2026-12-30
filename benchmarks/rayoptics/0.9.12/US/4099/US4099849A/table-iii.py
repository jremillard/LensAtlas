"""Camera lens, 8 elements, 28.7 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (39.897, 2.435, 1.52),  # 1
    (19.832, 8.5, None),
    (-111.18, 5.835, 1.802),
    (-55.111, 4.0, None),
    (17.557, 2.18, 1.807),  # 5
    (12.193, 10.789, None),
    (47.013, 2.433, 1.833),
    (-138.976, 3.39, None),
    (-23.286, 9.7, 1.837),
    (-21.573, 0.135, None),  # 10
    (51.904, 3.324, 1.848),
    (26.009, 2.682, None),
    (85.346, 1.0, 1.848),
    (31.429, 4.0, 1.776),
    (-43.746, 40.90726, None),  # 15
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
