"""Light field camera optics of a microscope, third example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (76.9808, 7.0, 1.68893),  # 1
    (27.6536, 1.5072, None),
    (29.0431, 11.0, 1.497),
    (-32.9997, 2.5, 1.68893),
    (-92.8698, 16.4761, None),  # 5
    (0.0, 4.3704, 1.80518),
    (-59.6493, 116.2472, None),
    (22.6263, 12.0, 1.68893),
    (18.101, 11.5285, None),
    (-20.8339, 11.3423, 1.80518),  # 10
    (33.6167, 4.2808, 1.43875),
    (-33.6167, 0.2, None),
    (52.2573, 12.0, 1.43875),
    (1830.5649, 6.1144, None),
    (-189.8306, 3.4331, 1.80518),  # 15
    (-38.9492, 20.0379, None),
    (0.0, 6.25, 1.56384),
    (0.0, 11.0, None),
    (35.0232, 5.5, 1.497),
    (-64.8748, 4.5, None),  # 20
    (-50.5176, 2.0, 1.801),
    (0.0, 41.989, None),
    (62.6438, 3.0, 1.80518),
    (-77.4269, 8.3202, None),
    (-26.963, 2.0, 1.801),  # 25
    (40.795, 38.5908, None),
    (88.3639, 2.8, 1.80518),
    (57.3177, 4.3, None),
    (121.5478, 5.0, 1.497),
    (-35.0232, 23.0, None),  # 30
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
out["f_camera"] = focal_length(build(ROWS[18:30]))
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
