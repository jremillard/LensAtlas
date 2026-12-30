"""Projection lens, 9 elements, 59.184 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 860.262  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (100.895, 3.0, 1.59143),  # 1
    (53.046, 10.0, None),
    (210.76, 10.0, 1.62408),
    (-206.408, 0.2, None),
    (103.776, 3.0, 1.66152),  # 5
    (40.64, 36.72, None),
    (-220.334, 2.0, 1.6966),
    (30.282, 9.3, 1.62408),
    (-536.612, 69.98, None),
    (-267.106, 2.0, 1.79192),  # 10
    (127.437, 7.6, 1.51825),
    (-118.744, 3.07, None),
    (-417.756, 6.7, 1.51825),
    (-86.225, 0.2, None),
    (215.46, 7.5, 1.51825),  # 15
    (-115.272, 170.7461, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
