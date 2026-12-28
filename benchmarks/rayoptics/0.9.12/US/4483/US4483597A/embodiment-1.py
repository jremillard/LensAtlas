"""US4483597A/embodiment-1: telephoto lens, 7 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (98.7017, 6.4, (1.497, 81.61)),  # 1
    (-886.0035, 0.7132, None),
    (68.5465, 3.2, (1.71736, 29.51)),
    (42.7293, 0.4, None),
    (42.4331, 8.0, (1.497, 81.61)),  # 5
    (123.1902, 0.7901, None),
    (36.4921, 5.2, (1.61405, 54.95)),
    (67.8212, 23.5, None),
    (0.0, 3.7, None),  # 9: stop
    (275.6826, 2.4, (1.68893, 31.08)),  # 10
    (18.6995, 8.6188, None),
    (-28.3202, 2.0101, (1.6935, 53.23)),
    (-43.8107, 2.0, None),
    (55.8572, 3.2, (1.79952, 42.24)),
    (-50.934, 36.7998, None),  # 15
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
