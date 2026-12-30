"""Close-up attachment on a 100 mm telephoto lens, 1.057 to 2.088 times life size. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d17, d23
    1: (109.1, 2.5, 45.51),
    2: (63.7, 48.578, 45.51),
}


def rows(d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (74.39, 4.38, 1.6425),  # 1
        (-369.102, 0.2, None),
        (36.993, 7.43, 1.6968),
        (-835.347, 0.98, None),
        (-290.874, 2.0, 1.5927),  # 5
        (27.082, 20.0, None),
        (64.764, 4.3, 1.7859),
        (473.491, 4.77, None),
        (31.18, 4.8, 1.8061),
        (75.635, 1.8, None),  # 10
        (152.788, 1.5, 1.80518),
        (25.817, 11.67, None),
        (-24.386, 1.8, 1.74),
        (-83.74, 4.5, 1.8061),
        (-32.411, 0.15, None),  # 15
        (250.715, 4.6, 1.72),
        (-54.589, d17, None),
        (-906.318, 3.7, 1.80518),
        (-67.189, 5.36, None),
        (-51.897, 1.5, 1.8061),  # 20
        (47.12, 10.2, None),
        (50.044, 5.43, 1.51633),
        (-466.238, d23, None),  # 23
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
out["fa"] = focal_length(build(table[0:6]))
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
