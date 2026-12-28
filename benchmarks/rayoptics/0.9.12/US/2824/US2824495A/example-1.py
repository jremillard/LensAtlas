"""US2824495A/example-1: camera lens, 7 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 100 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (101.14, 4.94, (1.6228, 56.9)),  # 1
    (56.47, 12.79, None),
    (146.22, 4.8, (1.623, 58.1)),
    (65.26, 45.05, None),
    (110.07, 16.53, (1.6261, 39.1)),  # 5
    (-188.08, 0.53, None),
    (51.35, 6.8, (1.4707, 67.2)),
    (173.06, 11.97, None),
    (0.0, 4.0, None),  # 9: stop
    (-105.23, 3.85, (1.699, 30.1)),  # 10
    (56.09, 4.48, None),
    (219.09, 3.19, (1.6727, 32.2)),
    (141.28, 11.21, (1.6779, 55.3)),
    (-55.6, 130.36, None),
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
