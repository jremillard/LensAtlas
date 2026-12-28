"""US2662447A/example-1: camera lens, 8 elements, 100 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 100 / 1.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (163.48, 3.74, (1.61959, 60.5)),  # 1
    (143.31, 1.87, None),
    (66.5, 3.44, (1.72713, 28.4)),
    (41.41, 15.74, (1.61966, 55)),
    (196.91, 0.28, None),  # 5
    (41.41, 11.79, (1.70329, 41.1)),
    (159.87, 1.55, None),
    (196.91, 3.35, (1.54826, 45.8)),
    (25.02, 11.45, None),
    (0.0, 9.26, None),  # 10: stop
    (-30.09, 2.0, (1.64819, 33.7)),
    (0.0, 10.31, (1.61959, 60.5)),
    (-41.41, 0.37, None),
    (288.32, 7.45, (1.69347, 53.5)),
    (-61.82, 66.602, None),  # 15
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
