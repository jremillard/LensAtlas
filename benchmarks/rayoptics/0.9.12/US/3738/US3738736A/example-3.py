"""US3738736A/example-3: camera lens, 7 elements, 100 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 1.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (125.969, 10.85, (1.79631, 40.8)),  # 1
    (968.992, 0.19, None),
    (56.202, 15.5, (1.76684, 46.6)),
    (115.31, 2.91, None),
    (155.039, 2.91, (1.68893, 31.1)),  # 5
    (35.754, 18.02, None),
    (0.0, 16.48, None),  # 7: stop
    (-35.601, 2.13, (1.7552, 27.5)),
    (0.0, 16.67, (1.77279, 49.5)),
    (-57.171, 0.19, None),  # 10
    (-237.5, 11.82, (1.713, 53.9)),
    (-67.054, 0.19, None),
    (176.357, 6.4, (1.76684, 46.6)),
    (-416.759, 74.2, None),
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
