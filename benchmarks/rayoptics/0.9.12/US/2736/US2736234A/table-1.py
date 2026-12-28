"""US2736234A/table-1: camera lens, 3 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 100 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (44.37, 6.42, (1.607, 59.5)),  # 1
    (0.0, 6.11, None),
    (0.0, 7.0, None),  # 3: stop
    (-75.08, 19.11, (1.648, 33.8)),
    (36.18, 5.19, None),  # 5
    (54.61, 5.46, (1.615, 55.5)),
    (-60.24, 70.09, None),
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
