"""Camera lens, 8 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-4488.98, 13.5, 1.6935),  # 1
    (-759.55, 0.42, None),
    (132.45, 4.0, 1.5213),
    (48.88, 12.0, None),
    (101.16, 4.0, 1.5182),  # 5
    (46.6, 23.22, None),
    (86.11, 40.0, 1.762),
    (-309.71, 10.97, None),
    (-333.34, 7.0, 1.7495),
    (-93.53, 8.6, None),  # 10
    (-78.73, 10.65, 1.8052),
    (166.05, 3.5, None),
    (-230.47, 6.5, 1.7725),
    (-61.73, 0.42, None),
    (1940.2, 5.4, 1.6935),  # 15
    (-168.51, 129.350937, None),  # 16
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
