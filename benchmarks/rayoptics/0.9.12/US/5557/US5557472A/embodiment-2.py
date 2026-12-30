"""Camera lens, 8 elements, 12.3 mm, f/0.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.62  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (21.907, 5.4, 1.834),  # 1
    (-285.74, 0.35, None),
    (64.604, 1.9, 1.5),
    (40.142, 1.6, None),
    (-68.464, 1.5, 1.5),  # 5
    (8.523, 6.15, None),
    (-8.209, 2.0, 1.84666),
    (-11.874, 3.02, None),
    (-141.119, 6.81, 1.84666),
    (17.702, 7.87, 1.7725),  # 10
    (-23.085, 0.1, None),
    (26.152, 6.09, 1.5),
    (-39.173, 0.1, None),
    (15.759, 5.69, 1.804),
    (32.932, 6.26, None),  # 15
    (0.0, 6.0, 1.49782),
    (0.0, -0.000147, None),  # 17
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
