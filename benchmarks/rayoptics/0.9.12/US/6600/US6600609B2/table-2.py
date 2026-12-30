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
    (0.39957, 0.07559, 1.77621),  # 1
    (1.40095, 0.00667, None),
    (0.27081, 0.06703, 1.49845),
    (0.77805, 0.02, None),
    (1.06317, 0.02305, 1.69416),  # 5
    (0.1904, 0.02756, None),
    (0.34394, 0.03334, 1.49845),
    (2.07266, 0.03334, None),
    (6.50174, 0.012, 1.6738),
    (0.1667, 0.02667, 1.83932),  # 10
    (0.25806, 0.22238, None),
    (0.85421, 0.04001, 1.56433),
    (-0.36656, 0.02444, None),
    (-0.21082, 0.02547, 1.72538),
    (-1.34158, 0.00667, None),  # 15
    (-0.78424, 0.07804, 1.77621),
    (-0.2551, 0.435037, None),  # 17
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
