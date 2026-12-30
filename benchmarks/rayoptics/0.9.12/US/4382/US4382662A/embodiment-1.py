"""Camera lens, 10 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (463.8, 14.8, 1.6935),  # 1
    (3128.72, 0.4, None),
    (116.14, 6.1, 1.5168),
    (49.77, 20.78, None),
    (132.28, 9.2, 1.4875),  # 5
    (58.18, 13.21, None),
    (469.04, 55.47, 1.8075),
    (-487.54, 10.98, None),
    (175.69, 8.82, 1.8052),
    (329.4, 12.34, None),  # 10
    (568.16, 18.34, 1.7725),
    (-114.45, 1.13, None),
    (-195.35, 6.72, 1.8052),
    (135.98, 7.95, None),
    (-516.94, 4.51, 1.8052),  # 15
    (2684.77, 13.61, 1.7725),
    (-120.56, 0.4, None),
    (1145.38, 13.5, 1.6968),
    (-178.15, 151.343, None),  # 19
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
