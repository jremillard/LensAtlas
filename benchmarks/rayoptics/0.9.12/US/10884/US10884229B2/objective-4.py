"""US10884229B2/objective-4: microscope objective, 16 elements, 1.803 mm, NA 1.486. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.35852

ROWS = [  # radius (0 is flat), thickness, index
    (6.6546, 2.1476, 1.738),  # 1
    (62.1642, 2.7471, None),
    (-25.6406, 0.9971, 1.63775),
    (2.5957, 1.85, None),
    (-2.5361, 3.4091, 1.755),  # 5
    (13.8634, 3.5551, 1.56907),
    (-5.4558, 0.3597, None),
    (-97.71, 0.75, 1.63775),
    (26.7569, 2.7708, 1.43875),
    (-10.2057, 0.8771, None),  # 10
    (19.3432, 0.75, 1.63775),
    (6.7129, 5.4936, 1.43875),
    (-8.2427, 0.75, 1.755),
    (-73.5, 0.1894, None),
    (10.2146, 4.6469, 1.43875),  # 15
    (-21.228, 0.95, 1.63775),
    (8.2417, 6.716, 1.43875),
    (-14.7319, 0.15, None),
    (32.1203, 2.2496, 1.56907),
    (-32.1203, 0.2097, None),  # 20
    (8.5504, 3.398, 1.56907),
    (37.8958, 0.12, None),
    (2.8995, 3.26, 1.755),
    (2.8807, 0.75, 1.51823),
    (0.0, 0.15, 1.51495),  # 25
    (0.0, 0.17, 1.52397),
    (0.0, 0.0, None),
]


def build(rows, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
print(json.dumps(out))
