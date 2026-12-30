"""Endoscope objective, 7 elements, 1 mm, f/6.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2115, 1.7682),  # 1
    (10.3168, 0.203, None),
    (0.0, 0.1692, 1.8044),
    (0.5041, 0.2538, None),
    (0.0, 1.7071, 1.788),  # 5
    (0.0, 2.4155, 1.788),
    (-1.761, 0.1816, None),
    (3.7237, 1.1223, 1.60311),
    (-1.3304, 0.7614, 1.84666),
    (-5.5838, 1.0873, None),  # 10
    (-1.8371, 1.3562, 1.64769),
    (0.0, 0.8857, 1.7725),
    (-2.7747, 1.67509, None),  # 13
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
