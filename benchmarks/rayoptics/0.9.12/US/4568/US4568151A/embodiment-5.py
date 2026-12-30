"""Camera lens, 5 elements, 10 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.5  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.1551, 0.7895, 1.72916),  # 1
    (8.5918, 0.2924, None),
    (-23.2949, 0.2924, 1.84666),
    (9.378, 0.4587, None),
    (0.0, 0.5268, None),  # 5
    (7.9042, 0.2632, 1.51633),
    (2.1197, 1.1696, 1.58904),
    (-9.5086, 1.3818, None),
    (-2.011, 0.3509, 1.72916),
    (-3.5087, 4.358215, None),  # 10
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
