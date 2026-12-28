"""US2895379A/example-1: camera lens, 7 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.6462, 0.0867, (1.691, 54.8)),  # 1
    (2.7042, 0.001, None),
    (0.4829, 0.151, (1.691, 54.8)),
    (-0.8083, 0.1068, (1.7, 41.2)),
    (0.2576, 0.0267, None),  # 5
    (0.0, 0.2857, None),  # 6: stop
    (-0.2992, 0.04, (1.648, 33.8)),
    (0.7178, 0.207, (1.691, 54.8)),
    (-0.5333, 0.001, None),
    (-7.1736, 0.09, (1.651, 58.6)),  # 10
    (-0.7853, 0.069, None),
    (0.996, 0.093, (1.651, 58.6)),
    (-3.3146, 0.424, None),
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
