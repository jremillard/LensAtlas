"""Camera lens for endoscopes, 5 elements, 18.899 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.94  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.05, 1.51633),  # 1
    (0.0, 9.8, 1.7725),
    (0.0, 1.0, 1.56384),
    (989.0, 1.0, None),
    (0.0, 1.0, None),  # 5
    (25.36, 3.0, 1.72916),
    (-25.92, 2.0, None),
    (-10.8433, 2.0, 1.7552),
    (15.7979, 1.7, None),
    (-133.5447, 3.0, 1.762),  # 10
    (-16.7274, 2.0394, None),
    (131.7501, 2.9674, 1.72916),
    (-14.4628, 14.0, None),
    (0.0, 3.08, 1.54814),
    (0.0, 0.05, None),  # 15
    (0.0, 1.6, 1.514),
    (0.0, 1.0, None),
    (0.0, 0.75, 1.51633),
    (0.0, 0.96, None),
    (0.0, -0.478638, None),  # 20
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
out["f_front"] = focal_length(build(ROWS[5:11]))
out["f_focus"] = focal_length(build(ROWS[11:13]))
print(json.dumps(out))
