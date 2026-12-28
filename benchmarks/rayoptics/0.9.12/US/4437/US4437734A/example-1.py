"""US4437734A/example-1: camera lens, 9 elements, 121.168 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 121.168 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (161.53, 1.5, (1.80518, 25.5)),  # 1
    (43.284, 10.0, (1.713, 53.9)),
    (-181.654, 0.2, None),
    (73.861, 5.5, (1.713, 53.9)),
    (-1704.595, 0.925, None),  # 5
    (-108.243, 4.7, (1.7847, 26.1)),
    (-34.631, 2.3, (1.6968, 55.6)),
    (49.671, 4.366, None),
    (0.0, 32.042, None),  # 9: stop
    (26.35, 13.6, (1.713, 53.9)),  # 10
    (250, 2.9, (1.72342, 38)),
    (27.045, 25.7, None),
    (-15.884, 2.4, (1.7847, 26.1)),
    (-21.077, 0.1, None),
    (70.7, 4.7, (1.6228, 56.7)),  # 15
    (-123.414, 58.798, None),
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
