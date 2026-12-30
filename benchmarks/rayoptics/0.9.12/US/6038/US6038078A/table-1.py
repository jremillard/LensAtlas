"""Projection lens, 10 elements, 1 mm, f/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.9966, 0.0359, 1.5799),  # 1
    (0.4234, 0.1009, 1.497),
    (3.3677, 0.0017, None),
    (0.4576, 0.0778, 1.7432),
    (1.9944, 0.1582, None),  # 5
    (2.4751, 0.0221, 1.49),
    (0.259, 0.1514, None),
    (0.3616, 0.0364, 1.7429),
    (1.305, 0.0378, None),
    (3.9804, 0.0193, 1.7982),  # 10
    (0.335, 0.1448, None),
    (-0.2572, 0.0249, 1.6727),
    (0.7018, 0.1091, 1.6204),
    (-0.4165, 0.0287, None),
    (3.46, 0.1005, 1.676),  # 15
    (-0.5309, 0.0017, None),
    (0.823, 0.0622, 1.7245),
    (8.7736, 0.2399, None),
    (0.0, 0.3317, 1.5163),
    (0.0, 0.000307, None),  # 20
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
