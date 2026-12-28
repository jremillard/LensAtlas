"""US3545845A/example-1: camera lens, 9 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 100 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (221, 10.0, (1.51633, 64.1)),  # 1
    (109.6, 24.0, None),
    (228, 23.5, (1.8363, 30.4)),
    (2495.6, 0.5, None),
    (133.5, 7.5, (1.62041, 60.3)),  # 5
    (43.6, 35.0, None),
    (-110, 35.0, (1.51633, 64.1)),
    (-138.1, 0.5, None),
    (179, 20.0, (1.5569, 48.5)),
    (-247.9, 4.0, None),  # 10
    (0.0, 1.0, None),  # 11: stop
    (68.5, 22.0, (1.56883, 56)),
    (-116, 4.5, (1.69895, 30)),
    (63.1, 11.0, None),
    (-124.5, 10.0, (1.58487, 53)),  # 15
    (-73.4, 0.5, None),
    (0.0, 9.5, (1.56732, 42.8)),
    (-106.4, 147.9035, None),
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
print(json.dumps(out))
