"""US5323270A/embodiment-1: camera lens, 8 elements, 392 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 392 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (198.577, 13.0, (1.49782, 82.6)),  # 1
    (-550.482, 1.0, None),
    (131.746, 16.6, (1.49782, 82.6)),
    (-1037.798, 7.56, None),
    (-555.893, 5.2, (1.75692, 31.6)),  # 5
    (304.686, 41.13, None),
    (245.724, 3.5, (1.49782, 82.6)),
    (551.583, 37.3781, None),
    (-1528.622, 5.7, (1.6727, 32.2)),  # 9: stop
    (-100.624, 2.5, (1.5168, 64.1)),  # 10
    (130.475, 3.85, None),
    (-200.681, 2.5, (1.56384, 60.7)),
    (81.646, 18.41, None),
    (378.614, 5.7, (1.49782, 82.6)),
    (-97.258, 56.5, None),  # 15
    (0.0, 2.0, (1.5168, 64.1)),
    (0.0, 96.5, None),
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
