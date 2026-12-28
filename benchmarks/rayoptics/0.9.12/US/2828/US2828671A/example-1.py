"""US2828671A/example-1: camera lens, 9 elements, 100 mm, f/1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 100 / 1.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (167.6, 8.7, (1.6073, 59.5)),  # 1
    (428.3, 0.6, None),
    (93, 8.5, (1.6073, 59.5)),
    (163.8, 1.4, None),
    (53.5, 19.4, (1.717, 47.9)),  # 5
    (872.1, 4.1, (1.5927, 35.4)),
    (33.3, 14.46, None),
    (0.0, 10.74, None),  # 8: stop
    (-42.6, 5.4, (1.6483, 33.8)),
    (135.7, 20.5, (1.717, 47.9)),  # 10
    (-58.1, 0.6, None),
    (116.3, 11.0, (1.717, 47.9)),
    (0.0, 0.6, None),
    (142.3, 2.9, (1.6259, 35.6)),
    (96.9, 7.8, (1.6385, 55.5)),  # 15
    (518, 46.1076, None),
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
