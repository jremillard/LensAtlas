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
    (0.41608, 0.07088, 1.77621),  # 1
    (2.84793, 0.00133, None),
    (0.30277, 0.05333, 1.49845),
    (0.85835, 0.01148, None),
    (1.77077, 0.02, 1.69416),  # 5
    (0.23239, 0.02531, None),
    (0.42436, 0.03333, 1.49845),
    (2.15612, 0.03333, None),
    (-11.3975, 0.012, 1.6738),
    (0.16666, 0.02667, 1.83932),  # 10
    (0.27954, 0.24069, None),
    (0.77171, 0.04, 1.56433),
    (-0.49975, 0.03397, None),
    (-0.21751, 0.01333, 1.72538),
    (-2.07488, 0.00667, None),  # 15
    (-1.18462, 0.06049, 1.77621),
    (-0.25516, 0.5224907, None),  # 17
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
