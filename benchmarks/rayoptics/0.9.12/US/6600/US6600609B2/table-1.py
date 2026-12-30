"""Telephoto lens, 9 elements, 1 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.42343, 0.07107, 1.77621),  # 1
    (3.85964, 0.0016, None),
    (0.30558, 0.054, 1.49845),
    (0.94549, 0.00973, None),
    (2.15041, 0.02033, 1.69416),  # 5
    (0.23598, 0.02393, None),
    (0.42167, 0.03333, 1.49845),
    (1.928, 0.03327, None),
    (-7.90178, 0.012, 1.6738),
    (0.1667, 0.02667, 1.83932),  # 10
    (0.27822, 0.25294, None),
    (0.80694, 0.04, 1.56433),
    (-0.49884, 0.03713, None),
    (-0.22037, 0.01333, 1.72538),
    (-2.21253, 0.0032, None),  # 15
    (-1.32331, 0.06347, 1.77621),
    (-0.25914, 0.5139647, None),  # 17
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f1"] = focal_length(build(ROWS[0:8]))
out["f2"] = focal_length(build(ROWS[8:11]))
out["f3"] = focal_length(build(ROWS[11:17]))
print(json.dumps(out))
