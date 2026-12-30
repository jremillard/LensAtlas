"""Camera lens, 8 elements, 90.5 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (111.405, 5.87, 1.51633),  # 1
    (1634.497, 0.2, None),
    (77.01, 3.0, 1.60311),
    (28.269, 15.9, None),
    (113.065, 2.5, 1.60311),  # 5
    (22.583, 9.08, 1.64769),
    (40.68, 25.48, None),
    (0.0, 10.0, None),
    (55.656, 6.24, 1.51633),
    (244.093, 16.09, None),  # 10
    (-137.776, 2.2, 1.834),
    (60.626, 10.79, 1.51633),
    (-49.064, 0.2, None),
    (286.7, 6.32, 1.51633),
    (-86.375, 185.316211, None),  # 15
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
