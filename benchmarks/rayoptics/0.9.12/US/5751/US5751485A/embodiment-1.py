"""US5751485A/embodiment-1: camera lens, 8 elements, 60 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # the stop is behind it, no result depends on that
EPD = 60 / 2.82

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (70.8774, 2.8, (1.76684, 46.79)),  # 1
    (-205.2345, 0.1, None),
    (17.8517, 3.5, (1.717, 48.06)),
    (35.801, 1.0, None),
    (93.5847, 1.2, (1.62588, 35.7)),  # 5
    (15.502, 6.04963, None),  # 6: stop
    (-23.4716, 1.2, (1.69895, 30.05)),
    (120.028, 9.0, (1.713, 53.89)),
    (-28.6509, 0.2, None),
    (312.7704, 2.8, (1.76684, 46.79)),  # 10
    (-60.9477, 1.23344, None),
    (280.3072, 4.2, (1.64831, 33.75)),
    (-38.6396, 1.5, None),
    (-36.7728, 1.5, (1.79631, 40.9)),
    (192.9172, 39.38439, None),  # 15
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
