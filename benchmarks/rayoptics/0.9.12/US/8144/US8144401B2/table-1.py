"""US8144401B2/table-1: projection lens, 13 elements, 20.62 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 20.62 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (166.18, 5.22, (1.73, 54.7)),  # 1
    (0.0, 0.15, None),
    (52.76, 2.66, (1.49, 70.2)),
    (25.73, 10.53, None),
    (-444.49, 1.93, (1.85, 23.8)),  # 5
    (33.82, 18.59, None),
    (-154.43, 2.42, (1.49, 70.2)),
    (40.62, 4.81, None),
    (56.04, 7.51, (1.81, 25.4)),
    (-86.23, 21.81, None),  # 10
    (45.04, 4.32, (1.71, 53.9)),
    (-291.19, 0.16, None),
    (19.68, 4.15, (1.77, 49.6)),
    (24.23, 3.41, None),
    (164.61, 1.61, (1.72, 29.5)),  # 15
    (23.25, 2.47, None),
    (37.68, 1.67, (1.85, 23.8)),
    (14.88, 5.7, (1.5, 81.5)),
    (-19.28, 2.68, (1.72, 29.5)),
    (-45.35, 0.24, None),  # 20
    (0.0, 0.24, None),  # 21: stop
    (29.47, 3.33, (1.77, 49.6)),
    (29.91, 2.36, None),
    (0.0, 2.3, (1.85, 23.8)),
    (-44.77, 28.4063, None),  # 25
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
