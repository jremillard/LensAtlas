"""Camera lens, 15 elements, 0.27154 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.014  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.14, 0.13, 1.805),  # 1
    (1.47, 0.26, None),
    (2.14, 0.13, 1.805),
    (1.47, 0.36, None),
    (6.308, 0.07, 1.805),  # 5
    (1.976, 0.06, None),
    (2.082, 0.26, 1.62),
    (0.0, 0.01, None),
    (2.341, 0.15, 1.623),
    (4.961, 0.01, None),  # 10
    (1.805, 0.22, 1.623),
    (12.664, 0.04, None),
    (5.981, 0.05, 1.658),
    (0.567, 0.16, None),
    (-1.086, 0.05, 1.669),  # 15
    (0.652, 0.15, 1.805),
    (7.039, 1.09, None),
    (-0.639, 0.05, 1.624),
    (-1.288, 0.1, None),
    (1.097, 0.1, 1.691),  # 20
    (-3.661, 0.46, None),
    (2.052, 0.1, 1.62),
    (-2.052, 0.01, None),
    (0.686, 0.13, 1.717),
    (26.527, 0.04, None),  # 25
    (-0.848, 0.16, 1.785),
    (0.535, 0.18, None),
    (1.614, 0.19, 1.72),
    (-0.639, 0.7808202, None),  # 29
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
