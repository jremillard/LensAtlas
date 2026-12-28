"""US2683396A/example-1: camera lens, 6 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (69.79, 6.61, (1.623, 58.1)),  # 1
    (222.62, 0.21, None),
    (43.53, 8.81, (1.6779, 55.3)),
    (158.6, 3.57, None),
    (198.03, 3.84, (1.6254, 35.6)),  # 5
    (28.98, 9.325, None),
    (0.0, 9.025, None),  # 7: stop
    (-31.2, 2.28, (1.6261, 39.1)),
    (133.8, 11.45, (1.6385, 55.5)),
    (-40.95, 0.21, None),  # 10
    (221.94, 6.46, (1.6385, 55.5)),
    (-84.3, 72.492, None),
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
