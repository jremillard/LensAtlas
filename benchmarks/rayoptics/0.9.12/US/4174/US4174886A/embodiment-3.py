"""Camera lens, 8 elements, 100 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (177.343, 4.13, 1.5714),  # 1
    (51.168, 34.85, None),
    (119.752, 29.05, 1.7725),
    (-68.46, 6.98, 1.6172),
    (-266.304, 0.33, None),  # 5
    (89.035, 7.96, 1.757),
    (111.312, 16.4, None),
    (-161.294, 11.38, 1.6398),
    (96.801, 8.42, None),
    (-259.252, 3.0, 1.8052),  # 10
    (105.488, 15.18, 1.7495),
    (-82.211, 0.33, None),
    (523.503, 8.08, 1.7856),
    (-190.489, 104.123036, None),  # 14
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
