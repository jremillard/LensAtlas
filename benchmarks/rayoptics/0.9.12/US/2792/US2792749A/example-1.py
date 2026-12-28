"""US2792749A/example-1: camera lens, 6 elements, 94 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 94 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.6, 12.0, (1.691, 54.8)),  # 1
    (0.0, 2.83, (1.6676, 41.9)),
    (44, 0.02, None),
    (19.39, 1.5, (1.7847, 25.7)),
    (15.2, 8.1, None),  # 5
    (0.0, 8.1, None),  # 6: stop
    (-15.2, 1.5, (1.7847, 25.7)),
    (-19.39, 0.02, None),
    (-54.8, 2.83, (1.6676, 41.9)),
    (0.0, 12.0, (1.691, 54.8)),  # 10
    (-28.4, 64.4496, None),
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
