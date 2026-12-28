"""US4550987A/example-1: camera lens, 6 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 100 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (35.906, 3.16, (1.51633, 64.1)),  # 1
    (743.002, 1.01, None),
    (-195.959, 1.13, (1.76182, 26.6)),
    (115.403, 0.05, None),
    (28.295, 2.91, (1.51633, 64.1)),  # 5
    (77.569, 23.12, None),
    (33.415, 1.46, (1.51633, 64.1)),
    (70.853, 1.092, None),
    (0.0, 9.548, None),  # 9: stop
    (-17.946, 0.92, (1.744, 44.7)),  # 10
    (29.599, 1.51, None),
    (35.016, 1.82, (1.64769, 33.8)),
    (-35.016, 32.5, None),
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
