"""Zoom photo system for a microscope, 45 to 900 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d14, d20
    1: (57.949, 36.675, 0.492, 3.795),
    2: (41.577, 4.993, 30.88, 21.462),
    3: (15.054, 45.96, 7.667, 30.231),
}


def rows(d8, d11, d14, d20):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (0.0, 171.0, None),  # 1
        (106.0143, 4.0678, 1.48749),
        (-105.4374, 0.11, None),
        (94.8357, 5.033, 1.497),
        (-65.2476, 2.0, 1.834),  # 5
        (-1384.1281, 44.6032, None),
        (330.8979, 4.2853, 1.48749),
        (-85.0918, d8, None),
        (35.8219, 1.4929, 1.72916),
        (9.9369, 1.4888, 1.76182),  # 10
        (13.4216, d11, None),
        (26.1077, 1.9772, 1.7495),
        (13.1333, 3.0409, 1.48749),
        (-21.8061, d14, None),
        (0.0, 1.5, None),  # 15
        (-25300.0, 3.2588, 1.6779),
        (-29.7574, 0.1, None),
        (16.783, 2.9961, 1.76182),
        (9.934, 2.998, 1.497),
        (-336.8033, d20, None),  # 20
        (-22.0556, 1.1986, 1.755),
        (14.4164, 1.7324, None),
        (-6.6079, 6.0423, 1.755),
        (33.4647, 4.8811, 1.48749),
        (-9.0389, 0.1, None),  # 25
        (-8062.4705, 2.2234, 1.755),
        (-25.5181, 40.9587, None),  # 27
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
