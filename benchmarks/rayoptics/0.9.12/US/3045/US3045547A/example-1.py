"""US3045547A/example-1: camera lens, 9 elements, 1 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-12.34, 0.258, (1.744, 44.9)),  # 1
    (1.927, 1.098, (1.5145, 54.6)),
    (-3.304, 0.037, None),
    (5.97, 0.489, (1.74, 28.2)),
    (-4.617, 0.208, (1.5111, 60.5)),  # 5
    (0.92, 3.213, None),  # 6: stop
    (100.5, 0.146, (1.6727, 32.2)),
    (3.388, 0.553, (1.5687, 63.1)),
    (-2.411, 0.005, None),
    (4.044, 0.393, (1.6779, 55.5)),  # 10
    (-8.571, 0.005, None),
    (2.763, 0.53, (1.6031, 60.7)),
    (-1.998, 0.115, (1.6989, 30.1)),
    (6.61, 1.9, None),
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
