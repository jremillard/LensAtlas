"""US3874770A/example-1: camera lens, 6 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (133.333, 5.556, (1.51454, 54.6)),  # 1
    (42.083, 22.222, None),
    (-258.333, 27.778, (1.5168, 64.2)),
    (-233.333, 0.278, None),
    (73.056, 37.5, (1.713, 53.9)),  # 5
    (-133.889, 4.891, None),
    (0.0, 12.331, None),  # 7: stop
    (-59.028, 4.167, (1.71736, 29.5)),
    (116.667, 3.75, None),
    (-123.611, 7.5, (1.74443, 49.4)),  # 10
    (-49.167, 0.278, None),
    (277.778, 6.944, (1.62041, 60.3)),
    (-188.669, 107.289, None),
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
