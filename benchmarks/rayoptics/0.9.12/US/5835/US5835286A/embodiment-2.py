"""Camera lens, 9 elements, 55 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (47.529, 5.5642, 1.804),  # 1
    (166.0697, 0.1, None),
    (29.1493, 5.5747, 1.7865),
    (54.6427, 1.2922, None),
    (100.0344, 1.9, 1.68893),  # 5
    (19.905, 1.9, 1.7859),
    (19.7377, 7.4732, None),
    (0.0, 4.2625, None),
    (-38.0892, 6.1567, 1.70154),
    (-17.2836, 1.9, 1.7495),  # 10
    (-51.9093, 0.1, None),
    (36.0019, 7.6754, 1.497),
    (-60.5726, 7.3838, None),
    (159.3934, 9.1431, 1.7725),
    (-168.6921, 11.6742, None),  # 15
    (-22.1595, 1.9, 1.51602),
    (-86.6002, 7.029619, None),  # 17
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
