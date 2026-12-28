"""US7158315B2/table-3: zoom lens, 17 elements, 71.4 to 294 mm, f/4 to 5.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d6, d13, d21, d32
    1: (71.4, 4.0, 1.5, 29.37034, 13.27877, 40.000016),
    2: (134.9, 4.4, 34.04735, 18.20055, 12.96969, 47.68717),
    3: (294.0, 5.87, 50.1931, 1.0, 12.95602, 74.998472),
}


def rows(d6, d13, d21, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (14220.551, 2.7079, (1.51633, 64.14)),  # 1
        (-321.5792, 15.80731, None),
        (69.9601, 1.8, (1.800999, 34.97)),
        (46.3766, 0.2, None),
        (45.9671, 11.3706, (1.496999, 81.54)),  # 5
        (-419.6274, d6, None),
        (-579.1168, 1.4, (1.804, 46.57)),
        (63.8363, 3.4452, None),
        (-52.7313, 1.4, (1.743198, 49.34)),
        (48.3987, 4.2542, (1.84666, 23.78)),  # 10
        (-107.9428, 0.8861, None),
        (-61.0721, 1.4, (1.804, 46.57)),
        (-623.8156, d13, None),
        (0.0, 1.0, None),  # 14: stop
        (166.9626, 3.9296, (1.639999, 60.08)),  # 15
        (-58.2127, 0.2, None),
        (57.0867, 5.4967, (1.496999, 81.54)),
        (-46.6872, 1.4, (1.800999, 34.97)),
        (1396.9076, 0.2, None),
        (34.3256, 3.4395, (1.58913, 61.13)),  # 20
        (91.8543, d21, None),
        (203.1166, 1.4, (1.84666, 23.78)),
        (40.7958, 3.2583, (1.522494, 59.84)),
        (-258.7153, 7.3113, None),
        (302.9723, 3.0588, (1.740769, 27.79)),  # 25
        (-35.3253, 0.2, None),
        (-36.4959, 1.4, (1.804, 46.57)),
        (40.5142, 4.903, None),
        (51.7471, 3.3861, (1.647689, 33.79)),
        (-82.2838, 9.1961, None),  # 30
        (-22.3825, 1.4, (1.804, 46.57)),
        (-41.2791, d32, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
