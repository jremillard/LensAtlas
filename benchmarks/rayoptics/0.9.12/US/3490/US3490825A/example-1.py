"""US3490825A/example-1: camera lens, 5 elements, 100 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 4.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-38.5, 1.5, (1.45854, 69.6)),  # 1
    (113.49, 1.0, None),
    (55.5, 5.0, (1.43387, 94.9)),
    (-52.896, 0.2, None),
    (24.5, 6.0, (1.43387, 94.9)),  # 5
    (-136.347, 3.794, None),
    (0.0, 4.706, None),  # 7: stop
    (-38, 2.0, (1.45854, 69.6)),
    (20.007, 7.0, None),
    (39, 4.0, (1.43387, 94.9)),  # 10
    (-60.456, 78.4842, None),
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
