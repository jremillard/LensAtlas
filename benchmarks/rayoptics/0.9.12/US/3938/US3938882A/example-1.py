"""Camera lens, 8 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (92.5, 3.95, 1.51633),  # 1
    (57.275, 9.52, None),
    (132.25, 5.32, 1.6935),
    (55.875, 9.42, None),
    (167.5, 7.5, 1.834),  # 5
    (1537.5, 2.5, None),
    (69.06, 26.5, 1.7859),
    (-178.523, 9.27, None),
    (-149.5, 9.0, 1.76182),
    (68.25, 9.67, None),  # 10
    (-159.375, 5.0, 1.74077),
    (80.75, 19.2, 1.8061),
    (-79.5, 3.75, None),
    (-951.448, 8.75, 1.7859),
    (-111.275, 96.51888, None),  # 15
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
out["f_a"] = focal_length(build(ROWS[0:4]))
out["f_b"] = focal_length(build(ROWS[0:8]))
print(json.dumps(out))
