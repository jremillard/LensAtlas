"""US2983192A/example-1: camera lens, 6 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.629, 0.0821, (1.6935, 53.5)),  # 1
    (1.4124, 0.002, None),
    (0.3788, 0.109, (1.6935, 53.5)),
    (2, 0.0245, (1.60545, 38)),
    (0.2481, 0.1384, None),  # 5
    (0.0, 0.137, None),  # 6: stop
    (-0.2528, 0.0246, (1.70035, 30.3)),
    (-1.8433, 0.00143, None),
    (-1.6313, 0.0918, (1.717, 47.9)),
    (-0.3143, 0.003, None),  # 10
    (5.5791, 0.067, (1.717, 47.9)),
    (-0.8779, 0.6932, None),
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
