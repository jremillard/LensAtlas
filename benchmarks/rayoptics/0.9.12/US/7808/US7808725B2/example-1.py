"""Telephoto lens, 6 elements, 9.545 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.48  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 8.8, 1.883),  # 1
    (0.0, 1.2, None),
    (0.0, 3.0, 1.8061),
    (0.0, 3.0, 1.8061),
    (0.0, 0.6, None),  # 5
    (0.0, 3.2, 1.8061),
    (0.0, 5.0, 1.8061),
    (0.0, 1.68, None),
    (9.535, 2.3, 1.72916),
    (-16.869, 1.0, 1.84666),  # 10
    (0.0, 0.15, None),
    (10.546, 1.6, 1.883),
    (18.46, 0.2, None),
    (0.0, 0.03, None),
    (0.0, 1.0, 1.494),  # 15
    (0.0, 0.15, None),
    (24.242, 2.5, 1.7725),
    (-8.754, 1.0, 1.84666),
    (0.0, 1.78, None),
    (-4.554, 1.4, 1.51633),  # 20
    (0.0, 0.03, 1.51),
    (0.0, 1.0, 1.61062),
    (0.0, 0.01, 1.52),  # 23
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
