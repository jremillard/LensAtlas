"""US7158310B2/embodiment-7: microscope objective, 13 elements, 4.5 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.1

ROWS = [  # radius (0 is flat), thickness, index
    (6.1329, 2.15, 1.738),  # 1
    (8.9051, 2.437, None),
    (0.0, 1.0, 1.61336),
    (4.5107, 2.5, None),
    (-6.4412, 1.0, 1.51633),  # 5
    (7.8019, 3.2775, 1.497),
    (-12.118, 0.2546, None),
    (0.0, 2.4509, 1.43875),
    (-9.2864, 1.5, 1.61336),
    (-15.5065, 0.445, None),  # 10
    (45.9757, 1.3951, 1.43875),
    (-41.6145, 0.3034, None),
    (11.0503, 5.0836, 1.43875),
    (-9.1509, 1.65, 1.61336),
    (0.0, 0.7549, None),  # 15
    (8.7137, 4.926, 1.43875),
    (-9.8202, 1.5, 1.61336),
    (-110.5711, 1.5, None),
    (15.4123, 1.7157, 1.43875),
    (-19.1818, 0.144, None),  # 20
    (3.0451, 3.3854, 1.755),
    (2.4507, 0.4, None),
    (0.0, 0.17, 1.523),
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
