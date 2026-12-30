"""Wide-angle lens, 9 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (168.775, 16.33, 1.55963),  # 1
    (741.14, 0.61, None),
    (172.106, 5.31, 1.59551),
    (43.912, 17.6, None),
    (173.906, 8.16, 1.60342),  # 5
    (433.407, 5.71, None),
    (489.846, 3.27, 1.55963),
    (49.096, 10.8, None),
    (85.318, 43.34, 1.71736),
    (-356.414, 8.16, None),  # 10
    (476.96, 19.0, 1.713),
    (-78.214, 4.29, None),
    (-84.221, 4.9, 1.80518),
    (157.638, 4.01, None),
    (-265.306, 10.28, 1.6968),  # 15
    (-68.231, 0.61, None),
    (-560.154, 9.15, 1.6968),
    (-130.765, 147.6, None),  # 18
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
out["f_b"] = focal_length(build(ROWS[0:8]))
out["f_a"] = focal_length(build(ROWS[0:6]))
print(json.dumps(out))
