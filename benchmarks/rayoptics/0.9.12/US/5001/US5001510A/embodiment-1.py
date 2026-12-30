"""Camera lens, 6 elements, 57.2 mm, f/5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 181.7  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 3.7091, 1.51633),  # 1
    (0.0, 2.9673, None),
    (0.0, 4.1542, 1.51633),
    (0.0, 7.715, None),
    (258.0288, 5.4747, 1.72),  # 5
    (-779.395, 0.2225, None),
    (78.8638, 3.6646, 1.62041),
    (23.0753, 31.1716, None),
    (42.8258, 16.0235, 1.8044),
    (-61.5599, 0.7567, None),  # 10
    (0.0, 3.991, None),
    (-35.3511, 2.908, 1.78472),
    (51.7811, 3.0415, None),
    (-39.2398, 4.362, 1.62041),
    (-27.3883, 0.8902, None),  # 15
    (188.8429, 5.1335, 1.61272),
    (-45.986, 19.1392, None),
    (0.0, 2.9673, 1.51633),
    (0.0, 69.7987, None),  # 19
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
out["image"] = focus(lens)
print(json.dumps(out))
