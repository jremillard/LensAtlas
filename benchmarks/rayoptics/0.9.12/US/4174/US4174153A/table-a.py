"""Zoom lens, 16 elements, 7 to 56 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.37  # no value depends on it

POSITIONS = {  # d7, d12, d14, d31
    1: (1.16, 23.915, 12.503, 13.546),
    2: (27.801, 2.959, 6.818, 13.546),
}


def rows(d7, d12, d14, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (180.615, 2.4, 1.805),  # 1
        (48.094, 5.65, 1.607),
        (242.533, 0.1, None),
        (55.8, 5.9, 1.62),
        (-1034.5, 0.1, None),  # 5
        (39.96, 3.9, 1.744),
        (81.34, d7, None),
        (126.36, 1.2, 1.691),
        (13.872, 5.15, None),
        (-33.159, 1.0, 1.62),  # 10
        (18.364, 3.1, 1.805),
        (84.0, d12, None),
        (-15.981, 1.0, 1.744),
        (-59.82, d14, None),
        (108.104, 3.383, 1.62),  # 15
        (-45.822, 0.123, None),
        (74.746, 2.706, 1.62),
        (-113.16, 1.23, None),
        (0.0, 6.15, 1.517),
        (0.0, 1.845, None),  # 20
        (0.0, 2.214, None),
        (36.455, 3.505, 1.62),
        (-116.115, 0.123, None),
        (19.468, 3.506, 1.62),
        (42.28, 4.92, None),  # 25
        (-20.498, 2.645, 1.847),
        (20.498, 3.998, None),
        (1124.045, 4.059, 1.713),
        (-15.055, 0.123, None),
        (18.079, 2.768, 1.62),  # 30
        (69.946, d31, None),  # 31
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
print(json.dumps(out))
