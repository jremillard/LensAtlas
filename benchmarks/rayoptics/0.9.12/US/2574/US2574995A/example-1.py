"""US2574995A/example-1: camera lens, 6 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.62, 6.4, (1.88, 41.1)),  # 1
    (91.5, 1.25, None),
    (43.51, 8.4, (1.755, 47.2)),
    (131.12, 2.83, None),
    (1176.6, 3.6, (1.647, 29.4)),  # 5
    (28.6, 5.417, None),
    (0.0, 5.093, None),  # 7: stop
    (1211.8, 2.6, (1.647, 29.4)),
    (44.2, 22.5, (1.804, 41.8)),
    (-22.12, 3.51, (1.777, 44.7)),  # 10
    (-116.39, 63.7, None),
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
