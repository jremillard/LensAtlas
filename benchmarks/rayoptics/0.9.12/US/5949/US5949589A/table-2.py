"""Camera lens, 10 elements, 1 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.524, 0.3, 1.70154),  # 1
    (7.266, 0.008, None),
    (1.679, 0.175, 1.76182),
    (0.961, 0.21, None),
    (1.995, 0.121, 1.72342),  # 5
    (0.856, 0.217, None),
    (5.909, 0.102, 1.72342),
    (0.947, 0.343, None),
    (12.955, 0.272, 1.84666),
    (-2.902, 0.393, None),  # 10
    (18.44, 0.786, 1.48749),
    (-1.195, 1.569, None),
    (-2.378, 0.346, 1.48749),
    (-0.743, 0.121, 1.84666),
    (-1.643, 0.081, None),  # 15
    (-5.33, 0.259, 1.62299),
    (-1.731, 0.008, None),
    (2.849, 0.285, 1.62299),
    (-6.493, 0.699, None),
    (0.0, 1.345, 1.5168),  # 20
    (0.0, 0.0009152899, None),  # 21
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
out["f_1R"] = focal_length(build(ROWS[8:10]))
print(json.dumps(out))
