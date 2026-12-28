"""US7158310B2/embodiment-3: microscope objective, 8 elements, 45 mm, NA 0.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (27.2037, 4.5524, 1.43875),  # 1
    (-13.7643, 1.7263, 1.48749),
    (0.0, 0.1456, None),
    (12.8532, 4.8337, 1.497),
    (-807.1999, 0.3428, None),  # 5
    (7.6436, 3.2984, 1.43875),
    (29.6562, 1.7813, 1.741),
    (4.747, 5.0716, None),
    (-8.4888, 1.4344, 1.741),
    (9.747, 8.0632, 1.497),  # 10
    (-15.3969, 0.97, None),
    (24.8478, 2.4262, 1.51633),
    (-15.4116, 13.074, None),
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
print(json.dumps(out))
