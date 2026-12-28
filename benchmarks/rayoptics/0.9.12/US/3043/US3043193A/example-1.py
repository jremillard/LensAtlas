"""US3043193A/example-1: camera lens, 6 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.65859, 0.07902, (1.69042, 54.8)),  # 1
    (1.60723, 0.00198, None),
    (0.3839, 0.13433, (1.61154, 58.86)),
    (12.49388, 0.03556, (1.58495, 40.65)),
    (0.25286, 0.1463, None),  # 5
    (0.0, 0.15003, None),  # 6: stop
    (-0.30937, 0.03951, (1.67718, 32.26)),
    (-2.38763, 0.10668, (1.69042, 54.8)),
    (-0.41256, 0.00198, None),
    (1.88293, 0.13433, (1.69042, 54.8)),  # 10
    (-0.89091, 0.604, None),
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
