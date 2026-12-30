"""Wide angle lens, 7 elements, 4.202 mm, f/3.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.21  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (11.9, 2.5, 1.58144),  # 1
    (30.0, 0.1, None),
    (6.85, 0.8, 1.7725),
    (2.9014, 1.66, None),
    (16.25, 0.7, 1.7725),  # 5
    (3.806, 0.87, None),
    (0.0, 5.9, 1.5168),
    (-4.573, 1.5, None),
    (0.0, 4.8467, None),
    (30.5, 1.8, 1.84666),  # 10
    (6.9, 3.2, 1.5168),
    (-8.1, 0.1, None),
    (17.58, 2.4, 1.5168),
    (-15.14, 8.4483, None),  # 14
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["fg1"] = focal_length(build(ROWS[0:6]))
out["fg2"] = focal_length(build(ROWS[6:8]))
out["fg3"] = focal_length(build(ROWS[9:14]))
out["fg23"] = focal_length(build(ROWS[6:14]))
print(json.dumps(out))
