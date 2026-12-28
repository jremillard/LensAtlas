"""US3819253A/example-1: camera lens, 6 elements, 300 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 300 / 4.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (89.944, 13.0, (1.48749, 70.1)),  # 1
    (-240.523, 4.0, None),
    (-234.162, 3.0, (1.6935, 53.3)),
    (427.76, 0.1, None),
    (95.45, 11.0, (1.618, 63.4)),  # 5
    (-613.827, 3.0, (1.7398, 31.7)),
    (184.817, 50.0, None),
    (0.0, 50.0, None),  # 8: stop
    (-41.868, 2.0, (1.713, 54)),
    (126.591, 4.0, (1.5927, 35.6)),  # 10
    (-57.411, 84.7866, None),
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
