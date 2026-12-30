"""Lens for a film scanner or microfilm projector that focuses at a constant magnification of 1/18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d16
    1: (2.05, 22.796, 0.07943915),
    2: (2.691, 21.877, 0.08060272),
}


def rows(d4, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-178.168, 1.0, 1.78831),  # 1
        (15.006, 1.6, None),
        (16.244, 2.7, 1.683),
        (50.962, d4, None),
        (18.26, 2.2, 1.67003),  # 5
        (288.268, 0.4, None),
        (10.96, 2.5, 1.72),
        (23.753, 0.55, None),
        (701.399, 2.2, 1.80518),
        (9.248, 2.5, None),  # 10
        (18.96, 2.8, 1.56567),
        (-23.961, 13.5, None),
        (-13.376, 1.7, 1.4931),
        (-24.209, d14, None),
        (0.0, 3.0, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
out["f1"] = focal_length(build(table[0:4]))
out["f2"] = focal_length(build(table[4:14]))
print(json.dumps(out))
