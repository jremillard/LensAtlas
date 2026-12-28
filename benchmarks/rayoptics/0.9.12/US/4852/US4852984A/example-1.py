"""US4852984A/example-1: camera lens, 11 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 100 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (135.32, 8.3, (1.60311, 60.7)),  # 1
    (-909.54, 0.18, None),
    (62.01, 8.83, (1.6968, 55.5)),
    (190.63, 0.18, None),
    (44.91, 10.67, (1.744, 44.8)),  # 5
    (99.45, 1.19, None),
    (125.98, 1.78, (1.80518, 25.4)),
    (32.33, 9.72, None),
    (1066.72, 1.78, (1.5725, 57.8)),
    (47.61, 5.93, None),  # 10
    (-138.94, 1.78, (1.62606, 39.2)),  # 11: stop
    (118.52, 5.93, (1.76182, 26.6)),
    (-347.51, 20.18, None),
    (-38.9, 2.37, (1.7552, 27.5)),
    (-592.62, 7.11, (1.7725, 49.6)),  # 15
    (-56.84, 0.24, None),
    (-254.19, 4.95, (1.7859, 44.2)),
    (-64.89, 0.24, None),
    (66.72, 6.62, (1.6968, 55.5)),
    (642.71, 47.0002, None),  # 20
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
print(json.dumps(out))
