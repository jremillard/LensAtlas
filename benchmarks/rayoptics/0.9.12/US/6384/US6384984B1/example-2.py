"""Telescope with a zoom eyepiece, 20 to 61 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d13, d18, d20
    1: (50.125, 26.209, 41.731, 15.3),
    2: (44.107, 56.344, 17.614, 15.1),
    3: (42.058, 75.002, 1.0, 20.8),
}


def rows(d10, d13, d18, d20):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (178.4, 16.7, 1.497),  # 1
        (-198.4, 2.4, None),
        (-198.4, 6.0, 1.67003),
        (-1583.3, 218.8, None),
        (-171.7, 2.6, 1.5168),  # 5
        (-243.9, 78.0, None),
        (0.0, 47.6, 1.5168),
        (0.0, 7.0, None),
        (0.0, 53.6, 1.5168),
        (0.0, d10, None),  # 10
        (-18.907, 6.0, 1.84666),
        (-13.467, 2.5, 1.58913),
        (55.762, d13, None),
        (261.87, 6.2, 1.6968),
        (-55.048, 0.3, None),  # 15
        (50.165, 13.7, 1.58913),
        (-32.5, 2.3, 1.84666),
        (-73.562, d18, None),
        (21.988, 5.0, 1.62041),
        (33.299, d20, None),  # 20
        (0.0, 0.0, None),  # 21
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
out["objective_f"] = focal_length(build(table[0:6]))
out["eyepiece_f_1"] = focal_length(build(table[10:20]))
table = rows(*POSITIONS[2])
out["eyepiece_f_2"] = focal_length(build(table[10:20]))
table = rows(*POSITIONS[3])
out["eyepiece_f_3"] = focal_length(build(table[10:20]))
out["gamma_1"] = None  # this program cannot calculate it
out["dioptre"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
