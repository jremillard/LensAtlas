"""Endoscope objective, 8 elements, 1 mm, f/5.088. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2376, 1.883),  # 1
    (0.5877, 0.6713, None),
    (2.1437, 0.4852, 1.64769),
    (-1.1471, 0.1114, None),
    (0.0, 0.0223, None),  # 5
    (0.0, 0.297, 1.52287),
    (0.0, 0.0223, None),
    (0.0, 1.1136, 1.52),
    (0.0, 0.0742, None),
    (2.7122, 0.8166, 1.51633),  # 10
    (-0.8444, 0.224, 1.84666),
    (-2.1696, 0.5197, None),
    (2.8953, 0.5197, 1.7725),
    (0.0, 1.2177, 1.52287),
    (0.0, 0.02966226, None),  # 15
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
