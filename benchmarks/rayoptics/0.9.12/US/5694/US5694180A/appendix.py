"""Afocal wide angle attachment for a laser projector, 5 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-665.0, 10.0, 1.6522),  # 1
    (46.0, 8.0, 1.6225),
    (-65.0, 10.0, None),
    (66.0, 8.0, 1.6225),
    (-489.0, 5.0, None),  # 5
    (31.0, 8.0, 1.6225),
    (727.0, 15.0, 1.6241),
    (18.0, 26.0, None),
    (164.0, 3.0, 1.7343),
    (20.0, 6.0, 1.6254),  # 10
    (-37.0, 0.1, None),
    (24.0, 4.0, 1.6225),
    (-156.0, 0.1, None),
    (13.0, 3.0, 1.6225),
    (33.0, 2.0, None),  # 15
    (-57.0, 3.0, 1.6241),
    (8.0, 6.0, 1.5749),
    (18.0, 10.0, None),
    (19.0, 7.0, 1.5749),
    (-832.0, 10.0, None),  # 20
    (25.0, 5.0, 1.7343),
    (104.0, 4.0, None),
    (-17.0, 2.0, 1.6522),
    (-307.0, 12.0, None),
    (-21.0, 2.0, 1.5187),  # 25
    (-50.0, 10.0, None),
    (-24.0, 2.0, 1.5187),
    (-40.0, 150.0474, None),  # 28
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
out["f_stage1"] = focal_length(build(ROWS[0:8]))
out["f_stage2"] = focal_length(build(ROWS[8:28]))
print(json.dumps(out))
