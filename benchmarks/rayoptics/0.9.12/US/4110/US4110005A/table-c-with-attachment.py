"""Camera lens, 16 elements, 0.1199 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 0.006  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (5.64, 0.1, 1.805),  # 1
    (1.35, 0.29, None),
    (5.64, 0.1, 1.805),
    (1.35, 0.21, None),
    (5.279, 0.084, 1.805),  # 5
    (1.67, 0.276, 1.62),
    (0.0, 0.004, None),
    (2.339, 0.1, 1.658),
    (4.191, 0.004, None),
    (1.583, 0.221, 1.658),  # 10
    (7.391, 0.029, None),
    (5.201, 0.038, 1.691),
    (0.459, 0.153, None),
    (-0.877, 0.038, 1.669),
    (0.639, 0.113, 1.805),  # 15
    (7.187, 1.198, None),
    (-0.576, 0.042, 1.624),
    (-1.459, 0.016, None),
    (1.055, 0.102, 1.689),
    (-1.682, 0.038, None),  # 20
    (0.0, 0.209, 1.517),
    (0.0, 0.138, None),
    (1.785, 0.088, 1.62),
    (-1.785, 0.004, None),
    (0.614, 0.109, 1.717),  # 25
    (15.718, 0.031, None),
    (-0.826, 0.251, 1.785),
    (0.468, 0.107, None),
    (0.967, 0.163, 1.72),
    (-0.618, 0.5850217, None),  # 30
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
out["f_a"] = focal_length(build(ROWS[0:4]))
print(json.dumps(out))
