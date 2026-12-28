"""US2604013A/example-1: camera lens, 7 elements, 100 mm, f/0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 0.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (144.45, 15.12, (1.611, 58.8)),  # 1
    (533.5, 8.78, None),
    (106.34, 16.48, (1.611, 58.8)),
    (263.3, 30.32, None),
    (-177.84, 7.56, (1.72, 29.3)),  # 5
    (62.83, 20.16, (1.734, 51.2)),  # 6: stop
    (193.16, 3.65, None),
    (103.06, 15.75, (1.611, 58.8)),
    (-873.8, 32.07, None),
    (42.61, 15.22, (1.697, 56.2)),  # 10
    (177, 21.07, None),
    (-46.97, 3.54, (1.523, 58.6)),
    (0.0, 6.6, None),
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
