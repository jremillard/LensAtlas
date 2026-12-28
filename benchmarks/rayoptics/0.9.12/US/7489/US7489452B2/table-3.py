"""US7489452B2/table-3: zoom lens, 16 elements, 61.5 to 242.83 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d6, d14, d21, d30
    1: (61.5, 4.1, 12.05, 30.41, 10.15, 66.40706),
    2: (130.01, 4.1, 49.67, 16.7, 4.4, 81.570795),
    3: (242.83, 4.1, 71.8, 3.0, 2.5, 91.462989),
}


def rows(d6, d14, d21, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (106.017, 2.5, (1.84666, 23.8)),  # 1
        (78.13, 1.15, None),
        (80.606, 8.67, (1.497, 81.6)),
        (-428.92, 1.83, None),
        (103.09, 4.0, (1.48749, 70.2)),  # 5
        (199.34, d6, None),
        (-206.316, 1.8, (1.7725, 49.6)),
        (33.981, 5.45, None),
        (-52.755, 1.7, (1.816, 46.6)),
        (55.651, 4.1, (1.84666, 23.8)),  # 10
        (-207.572, 0.73, None),
        (60.811, 4.0, (1.74, 28.3)),
        (250.0, 1.8, (1.816, 46.6)),
        (106.956, d14, None),
        (0.0, 1.08, None),  # 15: stop
        (100.799, 5.0, (1.43875, 95)),
        (-161.034, 0.1, None),
        (70.953, 4.1, (1.72916, 54.7)),
        (-174.961, 1.9, None),
        (-62.65, 2.1, (1.84666, 23.8)),  # 20
        (-376.756, d21, None),
        (35.816, 7.34, (1.618, 63.4)),
        (-303.628, 4.28, None),
        (238.542, 5.37, (1.7432, 49.3)),
        (31.339, 4.06, None),  # 25
        (335.096, 3.44, (1.60311, 60.7)),
        (-63.603, 0.3, None),
        (42.818, 11.1, (1.54814, 45.8)),
        (-22.593, 1.5, (1.804, 46.6)),
        (113.475, d30, None),  # 30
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
