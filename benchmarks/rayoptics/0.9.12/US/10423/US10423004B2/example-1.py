"""Telescope with image stabilizer, 12 x 32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (123.8952, 5.0, 1.58913),  # 1
    (-52.4236, 1.7, 1.6398),
    (-344.505, 9.200012, None),
    (42.01402, 5.0, 1.62041),
    (291.8954, 15.0, None),  # 5
    (-5000.0, 2.5, 1.62041),
    (32.21564, 15.0, None),
    (0.0, 50.0, 1.56883),
    (0.0, 1.2, None),
    (0.0, 41.0, 1.56883),  # 10
    (0.0, 10.0, None),
    (-90.0, 1.5, 1.5168),
    (36.45254, 9.148863, None),
    (0.0, 8.312495, None),
    (-90.0, 4.0, 1.5168),  # 15
    (-20.3404, 0.2, None),
    (2496.21, 1.5, 1.84666),
    (18.6, 8.0, 1.6968),
    (-31.9715, 0.2, None),
    (17.5, 5.0, 1.62041),  # 20
    (176.9582, 15.56361, None),
    (0.0, 0.0, None),  # 22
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
out["f_objective"] = focal_length(build(ROWS[0:11]))
out["gamma"] = None  # this program cannot calculate it
print(json.dumps(out))
