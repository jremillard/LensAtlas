"""US2346062A/example-1: camera lens, 4 elements, 100 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 100 / 8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (62.7, 11.1, (1.744, 45.8)),  # 1
    (0.0, 7.4, (1.649, 33.8)),
    (101.2, 13.8, None),
    (0.0, 14.0, None),  # 4: stop
    (-101.2, 7.4, (1.649, 33.8)),  # 5
    (0.0, 11.1, (1.744, 45.8)),
    (-62.7, 68.7712, None),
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
