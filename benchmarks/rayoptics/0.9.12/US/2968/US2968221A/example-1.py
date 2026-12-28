"""US2968221A/example-1: camera lens, 5 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.8, 5.5, (1.6668, 33.1)),  # 1
    (83, 0.12, None),
    (30.6, 9.8, (1.6935, 53.5)),
    (109.2, 2.1, (1.6889, 31.1)),
    (19.8, 9.4, None),  # 5
    (0.0, 10.0, None),  # 6: stop
    (-18.3, 2.4, (1.7283, 28.3)),
    (-24.3, 0.12, None),
    (-123, 7.8, (1.6204, 60.3)),
    (-28, 78.3744, None),  # 10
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
