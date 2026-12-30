"""Camera lens, 9 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (7518.8, 13.5, 1.6935),  # 1
    (-1494.77, 0.52, None),
    (117.92, 6.0, 1.511),
    (54.21, 12.0, None),
    (115.0, 6.0, 1.5111),  # 5
    (52.66, 30.72, None),
    (112.26, 14.0, 1.762),
    (694.93, 4.0, None),
    (1254.71, 22.0, 1.762),
    (-217.3, 14.5, None),  # 10
    (-427.72, 10.97, 1.7495),
    (-89.36, 8.6, None),
    (-74.06, 10.65, 1.8052),
    (192.94, 7.0, None),
    (-233.15, 11.5, 1.7725),  # 15
    (-75.97, 0.52, None),
    (1956.95, 12.5, 1.6968),
    (-141.52, 128.9414, None),  # 18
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
