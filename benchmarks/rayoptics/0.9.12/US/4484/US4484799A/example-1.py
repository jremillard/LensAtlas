"""Wide-angle zoom lens, 9 elements, 1 to 1.5045 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d18
    1: (0.945759, 1.399503),
    2: (0.174965, 1.714),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (1.658892, 0.047288, 1.72342),  # 1
        (0.804543, 0.113491, None),
        (1.27531, 0.047288, 1.80518),
        (0.786038, 0.179694, None),
        (23.849087, 0.041557, 1.72342),  # 5
        (1.21814, 0.006756, None),
        (0.923918, 0.160779, 1.80518),
        (22.190507, d8, None),
        (1.991961, 0.05911, 1.6935),
        (-7.437378, 0.008181, None),  # 10
        (0.686304, 0.075661, 1.744),
        (2.085653, 0.149156, None),
        (-1.560376, 0.141864, 1.80518),
        (0.845674, 0.056746, None),
        (-2.832972, 0.075661, 1.744),  # 15
        (-0.733727, 0.006755, None),
        (-8.332682, 0.056746, 1.6779),
        (-1.867355, d18, None),  # 18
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["fg1"] = focal_length(build(table[0:8]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
