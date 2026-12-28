"""US3467462A/example-1: camera lens, 5 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 100 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (35.9, 5.0, (1.5163, 64)),  # 1
    (-796.43, 3.0, None),
    (-117, 1.5, (1.7174, 29.5)),
    (86.77, 0.2, None),
    (26.6, 4.0, (1.5163, 64)),  # 5
    (46.32, 20.0, None),
    (52, 4.0, (1.6034, 38)),
    (-751.74, 1.0, None),
    (0.0, 10.0, None),  # 9: stop
    (-18, 1.0, (1.5111, 60.5)),  # 10
    (-58.21, 40.16, None),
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
