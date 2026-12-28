"""US7023628B1/embodiment-1: fisheye lens, 6 elements, 1.68 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.68 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.99, 1.0, (1.91, 35.47)),  # 1
    (4.15, 1.98, None),
    (17.42, 0.8, (1.816, 46.61)),
    (3.07, 5.32, None),
    (6.26, 1.14, (1.917, 21.51)),  # 5
    (39.78, 1.56, None),
    (0.0, 0.62, None),  # 7: stop
    (9.81, 1.82, (1.729, 54.67)),
    (-2.2, 0.4, (1.917, 21.51)),
    (-6.95, 0.06, None),  # 10
    (45.11, 1.03, (1.64, 60.15)),
    (-10.04, 3.5, None),
    (0.0, 0.4, (1.516, 64.17)),
    (0.0, 0.55, None),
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
