"""Projection lens, 6 elements, 31.9 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (14.422, 3.5, 1.67003),  # 1
    (-10.546, 1.2, 1.70154),
    (26.607, 2.3, None),
    (22.937, 1.0, 1.7856),
    (11.777, 9.3, None),  # 5
    (46.005, 4.5, 1.60311),
    (-23.265, 0.5, None),
    (12.504, 4.5, 1.6779),
    (-114.542, 1.5, 1.6815),
    (9.306, 16.69, None),  # 10
    (0.0, 3.0, 1.5168),
    (0.0, 0.08559498, None),  # 12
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
