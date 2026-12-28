"""US3748022A/example-1: camera lens, 9 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-5.776, 0.0975, (1.697, 48.5)),  # 1
    (-3.231, 0.0028, None),
    (1.816, 0.0418, (1.51633, 64)),
    (0.4944, 0.3462, None),
    (-0.9749, 0.0972, (1.70154, 41.1)),  # 5
    (-1.082, 0.0029, None),
    (1.072, 0.096, (1.7, 48)),
    (15.83, 0.0419, None),
    (1.333, 0.289, (1.7737, 49.2)),
    (124.1, 0.05267, None),  # 10
    (0.0, 0.10143, None),  # 11: stop
    (-3.877, 0.0279, (1.76182, 26.5)),
    (0.8554, 0.0905, None),
    (-1.17, 0.028, (1.80518, 25.4)),
    (13.96, 0.1226, (1.7737, 49.2)),  # 15
    (-0.6989, 0.0029, None),
    (1.97, 0.0827, (1.8061, 40.8)),
    (-3.278, 1.1066, None),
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
