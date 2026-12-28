"""US3030860A/example-1: camera lens, 6 elements, 10 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 10 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 2.205, (1.517, 64.5)),  # 1
    (20.35, 14.928, None),
    (67.25, 2.756, (1.617, 36.6)),
    (-67.25, 7.717, None),
    (6.39, 1.157, (1.517, 64.5)),  # 5
    (-38.14, 0.066, None),
    (4.18, 1.025, (1.541, 59.9)),
    (5.31, 0.766, None),
    (-33.52, 0.259, (1.649, 33.8)),
    (3.74, 1.876, None),  # 10
    (0.0, 1.9, None),  # 11: stop
    (13.59, 0.937, (1.517, 64.5)),
    (-7.82, 8.87, None),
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
