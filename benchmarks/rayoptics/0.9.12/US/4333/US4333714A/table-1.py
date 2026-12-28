"""US4333714A/table-1: camera lens, 7 elements, 28 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 28 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (61.85, 3.08, (1.564, 60.8)),  # 1
    (525.96, 0.2, None),
    (43.704, 2.0, (1.658, 57.3)),
    (10.686, 13.51, None),
    (27.96, 5.0, (1.723, 38)),  # 5
    (-88.64, 1.38, None),
    (-51.1, 4.0, (1.613, 58.6)),
    (-19.674, 0.22, None),
    (0.0, 4.0, None),  # 9: stop
    (-15.412, 1.5, (1.785, 26.1)),  # 10
    (56.41, 0.85, None),
    (-71.028, 2.6, (1.72, 50.3)),
    (-17.375, 0.2, None),
    (-239.3, 2.46, (1.697, 55.5)),
    (-26.573, 39.0, None),  # 15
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
