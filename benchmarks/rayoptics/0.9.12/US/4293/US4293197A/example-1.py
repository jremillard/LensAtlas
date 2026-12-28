"""US4293197A/example-1: telephoto lens, 8 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 100 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (28.45, 3.79, (1.497, 81.3)),  # 1
    (-373.8, 0.03, None),
    (27.31, 3.08, (1.497, 81.3)),
    (162.76, 1.88, None),
    (-335.17, 1.64, (1.8061, 40.9)),  # 5
    (27.03, 0.03, None),
    (14.07, 3.79, (1.497, 81.3)),
    (46.93, 13.96, None),
    (0.0, 1.0, None),  # 9: stop
    (-13.97, 1.11, (1.79952, 42.2)),  # 10
    (7.12, 0.0, None),
    (7.12, 1.81, (1.5927, 35.3)),
    (-29.56, 11.71, None),
    (-15.42, 0.76, (1.883, 40.8)),
    (-178.5, 0.64, None),  # 15
    (59.84, 1.87, (1.69895, 30.1)),
    (-16.86, 13.271, None),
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
