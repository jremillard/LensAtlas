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
    (117.7685, 5.0, 1.58913),  # 1
    (-54.8811, 1.7, 1.6398),
    (-409.448, 3.20003, None),
    (45.11286, 1.0, 1.64769),
    (30.2561, 5.0, 1.67),  # 5
    (226.0765, 15.0, None),
    (334.1271, 2.0, 1.64769),
    (-52.278, 1.0, 1.67),
    (32.58083, 18.0, None),
    (0.0, 50.0, 1.56883),  # 10
    (0.0, 1.2, None),
    (0.0, 41.0, 1.56883),
    (0.0, 10.0, None),
    (-90.0, 1.5, 1.5168),
    (36.45254, 7.958721, None),  # 15
    (0.0, 8.11424, None),
    (-90.0, 4.0, 1.5168),
    (-19.63, 0.2, None),
    (3147.821, 1.5, 1.84666),
    (18.64506, 8.0, 1.6968),  # 20
    (-32.7346, 0.2, None),
    (17.5, 5.0, 1.62041),
    (237.0839, 15.12728, None),
    (0.0, 0.0, None),  # 24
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
out["f_objective"] = focal_length(build(ROWS[0:13]))
out["gamma"] = None  # this program cannot calculate it
print(json.dumps(out))
