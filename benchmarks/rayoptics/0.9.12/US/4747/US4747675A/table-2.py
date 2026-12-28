"""US4747675A/table-2: eyepiece, 8 elements, 10 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 10 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-12.94, 0.94, (1.6727, 32.2)),  # 1: stop
    (17.67, 6.38, (1.6204, 60.3)),
    (-12.94, 0.44, None),
    (-58.39, 3.63, (1.6204, 60.3)),
    (-22.15, 0.44, None),  # 5
    (73.57, 9.57, (1.6204, 60.3)),
    (-17.67, 1.38, (1.7174, 29.5)),
    (-58.39, 0.44, None),
    (27.95, 6.82, (1.6204, 60.3)),
    (-73.57, 22.84, None),  # 10
    (-14.09, 1.88, (1.7883, 47.4)),
    (33.63, 6.88, (1.7552, 27.6)),
    (-46.46, -15.5717, None),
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
