"""Telephoto lens, 9 elements, 1000 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (574.378, 15.874, 1.56384),  # 1
    (-4226.62, 0.937, None),
    (346.447, 23.2, 1.56384),
    (-1149.73, 11.013, 1.55115),
    (417.488, 0.937, None),  # 5
    (263.895, 21.002, 1.56384),
    (-797.303, 10.31, 1.55115),
    (379.144, 72.279, None),
    (-14527.902, 12.943, 1.6405),
    (-210.254, 8.904, 1.6134),  # 10
    (211.793, 158.036, None),
    (-1393.439, 10.257, 1.51112),
    (487.395, 24.421, 1.68273),
    (-656.613, 591.834, None),
    (0.0, 6.105, 1.52249),  # 15
    (0.0, 0.02488298, None),  # 16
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
