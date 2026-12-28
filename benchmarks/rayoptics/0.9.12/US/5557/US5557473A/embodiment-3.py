"""US5557473A/embodiment-3: camera lens, 6 elements, 28.6 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 28.6 / 2.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (137.071, 3.0, (1.64831, 33.8)),  # 1
    (-4003.097, 0.2, None),
    (62.375, 2.0, (1.6516, 58.5)),
    (15.301, 21.1, None),
    (0.0, 1.1, None),  # 5
    (26.626, 6.3, (1.79668, 45.4)),
    (-60.568, 1.4, None),
    (0.0, 3.6, None),  # 8: stop
    (-26.792, 5.6, (1.7847, 26.1)),
    (33.729, 1.15, None),  # 10
    (-77.113, 2.2, (1.6968, 55.6)),
    (-22.209, 0.1, None),
    (84.648, 3.0, (1.713, 54)),
    (-47.047, 38.09, None),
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
