"""Projection lens, 13 elements, 1 to 1.3798 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d12, d16, d18, d27
    1: (0.39616, 0.21803, 0.14005, 0.22253, 0.000319943),
    2: (0.22796, 0.1613, 0.26279, 0.32472, 0.0003557615),
    3: (0.06659, 0.09282, 0.43604, 0.38132, 0.0003927972),
}


def rows(d8, d12, d16, d18, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (1.1021, 0.18787, 1.5168),  # 1
        (38.3647, 0.00536, None),
        (5.0385, 0.07697, 1.58144),
        (0.5989, 0.19372, None),
        (-2.6629, 0.04881, 1.497),  # 5
        (0.7502, 0.1384, None),
        (0.9125, 0.07646, 1.84666),
        (1.5435, d8, None),
        (8.1098, 0.07462, 1.7433),
        (-2.3253, 0.00563, None),  # 10
        (1.6822, 0.06794, 1.713),
        (51.626, d12, None),
        (0.0, 0.31164, None),
        (-4.5885, 0.09928, 1.65844),
        (-0.5298, 0.04506, 1.84666),  # 15
        (-1.0245, d16, None),
        (1.1503, 0.03755, 1.78472),
        (0.7149, d18, None),
        (-0.463, 0.04881, 1.78472),
        (-6.2404, 0.19724, 1.713),  # 20
        (-0.623, 0.00536, None),
        (-5.2543, 0.08069, 1.5168),
        (-1.8611, 0.00563, None),
        (2.9431, 0.14215, 1.84666),
        (-2.4311, 0.43637, None),  # 25
        (0.0, 0.88911, 1.51633),
        (0.0, d27, None),  # 27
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["fg1"] = focal_length(build(table[0:8]))
out["fg3"] = focal_length(build(table[13:16]))
out["fg5"] = focal_length(build(table[18:27]))
print(json.dumps(out))
