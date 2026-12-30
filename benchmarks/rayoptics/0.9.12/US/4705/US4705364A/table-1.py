"""Camera lens, 9 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (187.432, 24.992, 1.5168),  # 1
    (105.192, 49.984, None),
    (201.287, 9.997, 1.77279),
    (91.11, 55.483, None),
    (114.449, 24.992, 1.67003),  # 5
    (-737.24, 13.496, None),
    (326.483, 47.485, 1.6935),
    (-92.026, 23.993, 1.7552),
    (-207.78, 4.998, None),
    (0.0, 14.995, None),  # 10
    (-60.235, 4.998, 1.7847),
    (-139.846, 25.992, 1.6968),
    (-70.366, 2.499, None),
    (2086.164, 18.994, 1.79668),
    (-128.995, 8.997, None),  # 15
    (-72.981, 9.997, 1.58144),
    (-215.418, 103.904, None),  # 17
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
out["f_front"] = focal_length(build(ROWS[0:4]))
out["f_L2"] = focal_length(build(ROWS[2:4]))
out["f_L3"] = focal_length(build(ROWS[4:9]))
print(json.dumps(out))
