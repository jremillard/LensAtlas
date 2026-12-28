"""US6317275B1/embodiment-1: camera lens, 9 elements, 148.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 148.5 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (112.539, 6.09, (1.60311, 60.7)),  # 1
    (1176.186, 0.2, None),
    (51.302, 6.43, (1.618, 63.4)),
    (98.325, 0.2, None),
    (40.185, 8.1, (1.618, 63.4)),  # 5
    (115.81, 3.45, (1.6398, 34.5)),
    (28.271, 9.07, None),
    (436.421, 3.13, (1.80518, 25.4)),
    (-296.144, 3.0, (1.65844, 50.9)),
    (62.204, 15.0, None),  # 10
    (0.0, 8.24, None),  # 11: stop
    (-56.679, 3.0, (1.57501, 41.5)),
    (45.758, 7.49, (1.56883, 56.3)),
    (-62.358, 10.2, None),
    (104.769, 4.58, (1.72, 42)),  # 15
    (-1878.877, 75.54, None),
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
