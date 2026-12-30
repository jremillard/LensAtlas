"""Mapping camera lens, 11 elements, 1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (4.2149, 0.0722, 1.51985),  # 1
    (0.477, 0.2196, None),
    (0.642, 0.2297, 1.70065),
    (1.9039, 0.0984, 1.52294),
    (0.7094, 0.0345, None),  # 5
    (0.6349, 0.1967, 1.69649),
    (-0.6241, 0.0394, 1.55156),
    (0.7164, 0.0623, 1.69649),
    (1.6418, 0.0842, None),
    (-6.4468, 0.128, 1.43495),  # 10
    (-0.2319, 0.0017, None),
    (-0.2333, 0.1588, 1.7343),
    (-0.4537, 0.0013, None),
    (1.4434, 0.1645, 1.72794),
    (-3.0995, 0.0722, 1.57126),  # 15
    (1.3011, 0.333, None),
    (-0.4671, 0.0722, 1.51859),
    (-1.2586, 0.269164, None),  # 18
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
