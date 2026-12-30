"""Endoscope objective, 4 elements, 1.04767 mm, f/4.774. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.052  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3072, 1.88815),  # 1
    (0.7179, 0.5222, None),
    (4.1175, 1.6897, 1.83945),
    (-1.6679, 0.0461, None),
    (0.0, 0.0461, None),  # 5
    (0.0, 1.2289, 1.523),
    (0.0, 0.0768, None),
    (2.9343, 1.106, 1.75844),
    (-1.4597, 0.4608, 1.97189),
    (-4.7856, 0.5709, None),  # 10
    (0.0, 0.768, 1.51825),
    (0.0, 0.0154, 1.515),
    (0.0, 0.768, 1.6135),  # 13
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
