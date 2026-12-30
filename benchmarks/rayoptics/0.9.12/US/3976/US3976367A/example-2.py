"""Camera lens, 13 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (219.2, 5.84, 1.6968),  # 1
    (110.9, 78.58, None),
    (2434.5, 39.0, 1.5955),
    (-369.4, 0.53, None),
    (132.9, 8.91, 1.6237),  # 5
    (59.3, 37.58, None),
    (185.1, 14.6, 1.8061),
    (85.4, 12.17, None),
    (0.0, 3.89, 1.5168),
    (0.0, 4.86, None),  # 10
    (420.8, 11.44, 1.834),
    (92.6, 20.88, 1.7552),
    (-165.7, 7.3, None),
    (134.7, 24.34, 1.5892),
    (-211.6, 1.85, None),  # 15
    (35056.8, 8.42, 1.8051),
    (77.4, 13.13, 1.67),
    (169.7, 9.73, None),
    (-3408.3, 17.72, 1.6134),
    (-105.6, 0.43, None),  # 20
    (299.0, 5.89, 1.8466),
    (106.5, 14.6, None),
    (841.8, 18.45, 1.5891),
    (-147.5, 183.95, None),  # 24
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
out["f_a"] = focal_length(build(ROWS[0:8]))
out["f_b"] = focal_length(build(ROWS[0:13]))
out["f_c"] = focal_length(build(ROWS[0:15]))
print(json.dumps(out))
