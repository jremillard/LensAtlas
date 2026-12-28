"""US7199938B2/embodiment-2: microscope objective, 14 elements, 3 mm, NA 1.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.88

ROWS = [  # radius (0 is flat), thickness, index
    (13.483, 2.9042, 1.738),  # 1
    (-16.6902, 5.8611, 1.603),
    (5.2834, 4.6577, None),
    (-5.8307, 1.0, 1.673),
    (8.0837, 4.663, 1.603),  # 5
    (-9.7467, 0.6, None),
    (120.5347, 1.6894, 1.43875),
    (-16.728, 0.2, None),
    (38.7752, 1.0, 1.63775),
    (6.9608, 6.5836, 1.43875),  # 10
    (-10.7554, 1.0, 1.61336),
    (-20.1407, 0.2, None),
    (9.5708, 5.4381, 1.43875),
    (-63.6424, 1.0, 1.673),
    (6.8647, 5.8013, 1.497),  # 15
    (-14.6612, 0.2, None),
    (11.8564, 1.8, 1.755),
    (0.0, 0.1, None),
    (2.6321, 2.6875, 1.804),
    (3.0948, 0.8, 1.51633),  # 20
    (0.0, 0.15, 1.51548),
    (0.0, 0.17, 1.521),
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
out["bf"] = float(lens.bfl)
out["fg1"] = float(build(ROWS[18:20]).fl_obj)
out["fg2"] = float(build(ROWS[16:18]).fl_obj)
out["fg3"] = float(build(ROWS[6:16]).fl_obj)
out["fg4"] = float(build(ROWS[3:6]).fl_obj)
out["fg5"] = float(build(ROWS[0:3]).fl_obj)
print(json.dumps(out))
