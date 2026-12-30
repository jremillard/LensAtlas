"""Zoom lens, 10 elements, 41.635 to 79.203 mm, f/4.03 to 5.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d18, d20
    1: (25.41124, 8.50475, 1.02639, 49.6773),
    2: (12.32584, 9.71815, 11.94699, 49.67449),
    3: (1.97394, 11.54295, 28.37009, 49.67391),
}


def rows(d6, d11, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (71.4, 1.6, 1.6516),  # 1
        (18.7, 8.3, None),
        (-93.3, 1.1, 1.6968),
        (206.86, 0.5, None),
        (31.1, 3.3, 1.68893),  # 5
        (80.8811, d6, None),
        (27.24, 3.8, 1.6228),
        (-41.0, 1.0, 1.72342),
        (-176.15, 1.0, None),
        (21.3, 1.0, 1.7552),  # 10
        (15.8899, d11, None),
        (0.0, 0.5, None),
        (15.36, 4.0, 1.54814),
        (115.2212, 1.0, None),
        (-118.5, 6.0, 1.7495),  # 15
        (15.624, 1.5, None),
        (29.5, 4.5, 1.67003),
        (-66.4454, d18, None),
        (78.2, 1.5, 1.64),
        (55.1518, d20, None),  # 20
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
out["f_G1"] = focal_length(build(table[0:6]))
print(json.dumps(out))
