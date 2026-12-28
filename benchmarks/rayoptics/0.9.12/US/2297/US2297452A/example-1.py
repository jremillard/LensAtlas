"""US2297452A/example-1: camera lens, 6 elements, 100 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 1.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (78.9, 17.76, (1.5338, 55.4)),  # 1
    (-167.68, 3.94, (1.7283, 28.3)),
    (-1183.62, 2.96, None),
    (50.8, 18.74, (1.623, 58.1)),
    (-986.34, 3.94, (1.7283, 28.3)),  # 5
    (98.64, 6.82, None),
    (0.0, 6.0, None),  # 7: stop
    (0.0, 5.92, (1.6073, 49.2)),
    (28.6, 12.82, None),
    (47.34, 13.32, (1.6074, 56.7)),  # 10
    (-108.5, 34.875, None),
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
