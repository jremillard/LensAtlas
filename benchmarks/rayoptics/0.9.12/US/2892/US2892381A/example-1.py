"""US2892381A/example-1: camera lens, 6 elements, 1219.2 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1219.2 / 4.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (441.579, 42.6466, (1.61272, 58.6)),  # 1
    (1027.227, 3.7592, None),
    (298.1198, 31.2928, (1.60565, 37.9)),
    (147.2946, 81.3816, (1.62041, 60.3)),
    (214.7316, 6.774, None),  # 5
    (0.0, 268.689, None),  # 6: stop
    (-236.2454, 75.1332, (1.62041, 60.3)),
    (-161.163, 34.8234, (1.60565, 37.9)),
    (-351.2058, 3.7592, None),
    (10433.81, 43.815, (1.60565, 37.9)),  # 10
    (-764.413, 772.033, None),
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
