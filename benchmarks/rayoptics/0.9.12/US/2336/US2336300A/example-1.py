"""US2336300A/example-1: camera lens, 6 elements, 100 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 100 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (39, 6.5, (1.62, 60.4)),  # 1
    (201.8, 0.2, None),
    (103.6, 2.0, (1.617, 38.5)),
    (27, 7.5, (1.744, 45.7)),
    (194.6, 2.0, None),  # 5
    (-132.2, 1.9, (1.605, 43.6)),
    (28.9, 5.7, None),
    (0.0, 5.0, None),  # 8: stop
    (1290, 2.0, (1.523, 50.9)),
    (38.5, 8.0, (1.62, 60.4)),  # 10
    (-62.2, 73.3, None),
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
