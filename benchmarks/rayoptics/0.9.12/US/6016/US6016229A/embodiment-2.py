"""Wide angle lens, 7 elements, 4.21 mm, f/3.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.21  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (12.3245, 2.5186, 1.54814),  # 1
    (38.3897, 0.1, None),
    (7.1482, 1.0, 1.77279),
    (2.6536, 1.393, None),
    (11.0226, 1.2, 1.77279),  # 5
    (3.4012, 0.6508, None),
    (129.2026, 4.973, 1.5168),
    (-3.86354, 1.5632, None),
    (0.0, 4.0605, None),
    (167.1742, 1.0756, 1.80458),  # 10
    (6.5225, 3.0151, 1.5168),
    (-7.7212, 0.1, None),
    (14.296, 2.6401, 1.5168),
    (-12.3161, 8.2, None),  # 14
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
