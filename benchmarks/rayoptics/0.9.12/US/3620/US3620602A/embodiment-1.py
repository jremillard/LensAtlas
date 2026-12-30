"""Afocal zoom attachment for a cine camera, 0.65 to 1.94 times, 7 lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10
    1: (2.3, 25.462),
    2: (23.7, 3.667),
}


def rows(d5, d10):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (44.36, 4.7, 1.62041),  # 1
        (404.16, 0.1, None),
        (41.755, 4.2, 1.62041),
        (293.2, 0.85, 1.76182),
        (57.173, d5, None),  # 5
        (-136.5, 3.0, 1.7552),
        (-29.525, 0.7, 1.62041),
        (18.19, 3.0, None),
        (66.855, 0.8, 1.62041),
        (25.053, d10, None),  # 10
        (36.93, 1.4, 1.63854),
        (0.0, 0.0, None),  # 12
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
out["f_group2"] = focal_length(build(table[5:10]))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
print(json.dumps(out))
