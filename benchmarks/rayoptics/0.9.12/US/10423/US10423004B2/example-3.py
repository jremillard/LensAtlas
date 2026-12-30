"""Telescope with image stabilizer, 12 x 42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (111.3414, 6.5, 1.58913),  # 1
    (-94.7215, 2.0, 1.6398),
    (-2680.0, 24.33875, None),
    (47.69163, 2.0, 1.66755),
    (29.61308, 7.0, 1.618),  # 5
    (289.2566, 18.02091, None),
    (-2184.3, 3.0, 1.62004),
    (-87.1396, 1.5, 1.618),
    (35.7976, 7.6517, None),
    (0.0, 50.0, 1.56883),  # 10
    (0.0, 1.2, None),
    (0.0, 41.0, 1.56883),
    (0.0, 10.0, None),
    (-90.0, 1.5, 1.5168),
    (41.78046, 8.99949, None),  # 15
    (0.0, 9.087886, None),
    (-90.0, 6.0, 1.5168),
    (-20.0545, 0.2, None),
    (369.963, 1.5, 1.84666),
    (20.49168, 8.0, 1.6968),  # 20
    (-44.9397, 0.2, None),
    (18.93301, 5.0, 1.62041),
    (150.0, 17.46637, None),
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
