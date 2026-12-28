"""US3830559A/example-1: camera lens, 10 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 100 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (171.815, 20.41, (1.757, 47.9)),  # 1
    (529.953, 0.82, None),
    (206.162, 7.35, (1.62, 60.3)),
    (73.791, 8.16, None),
    (119.366, 6.12, (1.62, 60.3)),  # 5
    (54.314, 11.84, None),
    (91.723, 6.12, (1.67, 57.3)),
    (60.836, 14.29, None),
    (96.534, 6.12, (1.773, 49.6)),
    (56.518, 46.94, (1.596, 39.2)),  # 10
    (-237.28, 3.75, None),
    (0.0, 6.05, None),  # 12: stop
    (-442.731, 42.86, (1.773, 49.6)),
    (-51.983, 6.53, (1.689, 31.1)),
    (229.59, 9.18, None),  # 15
    (-283.402, 11.22, (1.697, 55.6)),
    (-88.571, 0.82, None),
    (374.903, 15.51, (1.697, 55.6)),
    (-229.223, 156.2642, None),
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
