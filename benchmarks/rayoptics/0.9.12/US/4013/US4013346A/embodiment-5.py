"""Enlarging lens, 9 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (87.791, 7.908, 1.6516),  # 1
    (232.55, 0.659, None),
    (34.433, 7.908, 1.6516),
    (79.84, 0.198, None),
    (45.657, 6.59, 1.5687),  # 5
    (82.021, 2.636, 1.74),
    (51.276, 0.33, None),
    (31.693, 2.636, 1.8074),
    (19.913, 22.406, None),
    (-17.122, 2.636, 1.7495),  # 10
    (-46.428, 3.954, 1.6516),
    (-30.653, 0.198, None),
    (-55.529, 6.59, 1.64),
    (-29.462, 0.198, None),
    (-82.255, 7.908, 1.64),  # 15
    (-41.944, 44.47492, None),  # 16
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
out["f_I"] = focal_length(build(ROWS[0:9]))
out["f_II"] = focal_length(build(ROWS[9:16]))
print(json.dumps(out))
