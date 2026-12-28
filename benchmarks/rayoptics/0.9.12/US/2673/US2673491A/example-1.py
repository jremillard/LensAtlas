"""US2673491A/example-1: camera lens, 6 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.5895, 0.07516, (1.67125, 47.1)),  # 1
    (1.69657, 0.00236, None),
    (0.38554, 0.08053, (1.67125, 47.1)),
    (0.81537, 0.0655, (1.69842, 30.1)),
    (0.25502, 0.10931, None),  # 5
    (0.0, 0.09481, None),  # 6: stop
    (-0.28992, 0.02362, (1.60266, 38.4)),
    (0.81537, 0.12134, (1.65953, 57)),
    (-0.40771, 0.00376, None),
    (8.74182, 0.06443, (1.7174, 48.1)),  # 10
    (-0.79459, 0.71436, None),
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
