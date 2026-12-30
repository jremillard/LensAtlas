"""Zoom copying lens, 189 mm F/6.7, magnification 0.64 to 1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8
    1: (8.11, 404.333),
    2: (3.0, 346.613),
    3: (11.27, 251.982),
}


def rows(d6, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (40.481, 7.37, 1.6935),  # 1
        (129.883, 4.43, None),
        (-238.638, 2.0, 1.60342),
        (38.494, 15.22, None),
        (104.996, 4.34, 1.6968),  # 5
        (-104.996, d6, None),
        (201.874, 6.0, 1.54072),
        (80.277, d8, None),  # 8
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
out["f_first"] = focal_length(build(table[0:6]))
out["f_second"] = focal_length(build(table[6:8]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
