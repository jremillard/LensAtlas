"""Telephoto lens, 17 elements, 294.33 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (265.067, 5.2, 1.58913),  # 1
    (-1490.468, 1.0, None),
    (59.582, 12.5, 1.43875),
    (435.993, 2.0, 1.6968),
    (172.557, 26.62, None),  # 5
    (57.861, 2.0, 1.7725),
    (33.305, 13.3, 1.43875),
    (-2433.738, 3.83, None),
    (1376.956, 5.4, 1.62588),
    (-79.834, 1.5, 1.79952),  # 10
    (265.36, 17.02, None),
    (405.447, 2.0, 1.8081),
    (-4629.782, 1.0, 1.64),
    (51.816, 30.4, None),
    (0.0, 2.04, None),  # 15
    (43.323, 1.76, 1.84666),
    (28.126, 4.81, 1.48749),
    (-260.562, 12.64, None),
    (76.376, 3.0, 1.80518),
    (-77.0, 1.0, 1.603),  # 20
    (24.084, 2.89, None),
    (-57.663, 1.2, 1.83481),
    (64.994, 3.5, None),
    (45.024, 3.8, 1.651),
    (-77.402, 2.19, None),  # 25
    (40.47, 1.5, 1.755),
    (19.851, 4.5, 1.56732),
    (80.023, 45.051074, None),  # 28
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
