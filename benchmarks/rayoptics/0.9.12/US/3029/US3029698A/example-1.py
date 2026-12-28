"""US3029698A/example-1: camera lens, 6 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.73853, 0.12463, (1.72, 50.31)),  # 1
    (2.26782, 0.00103, None),
    (0.31446, 0.09801, (1.6583, 57.29)),
    (0.62268, 0.01642, (1.65446, 33.79)),
    (0.23665, 0.1382, None),  # 5
    (0.0, 0.13998, None),  # 6: stop
    (-0.31542, 0.03665, (1.69895, 30.05)),
    (-5.25016, 0.09698, (1.691, 54.8)),
    (-0.3915, 0.00341, None),
    (5.42416, 0.05961, (1.7495, 35)),  # 10
    (-0.92029, 0.63664, None),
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
