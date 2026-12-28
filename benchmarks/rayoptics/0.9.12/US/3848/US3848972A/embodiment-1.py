"""US3848972A/embodiment-1: camera lens, 6 elements, 84.992 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 84.992 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.415, 6.24, (1.651, 56.15)),  # 1
    (382.376, 0.15, None),
    (29.457, 1.8, (1.60311, 60.7)),
    (19.612, 8.87, (1.691, 54.84)),
    (53.405, 3.6, None),  # 5
    (119.915, 1.4, (1.80518, 25.43)),
    (18.538, 7.5, None),
    (0.0, 10.0, None),  # 8: stop
    (125.044, 7.6, (1.697, 48.51)),
    (-17.176, 0.9, (1.62299, 58.14)),  # 10
    (-122.866, 42.3274, None),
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
