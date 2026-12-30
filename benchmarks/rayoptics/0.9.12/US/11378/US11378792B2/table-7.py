"""Oil immersion microscope objective for a smartphone microscope, 100x, NA 1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.095  # no value depends on it
DISTANCE = 0.17  # of the object
OBJECT_INDEX = 1.52308

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.23, 1.515),  # 1
    (0.0, 0.88, 1.51633),
    (-0.867, 0.08, None),
    (-7.059, 1.53, 1.6425),
    (-2.385, 0.22, None),  # 5
    (14.444, 1.41, 1.7495),
    (4.55, 2.15, 1.497),
    (-4.516, 2.03, None),
    (16.797, 1.04, 1.72825),
    (4.005, 1.72, 1.50137),  # 10
    (-27.689, 33.6, None),
    (0.0, 150.0, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
