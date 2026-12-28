"""US4770516A/example-5: camera lens, 9 elements, 100.12 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100.12 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (64, 4.45, (1.7859, 44.2)),  # 1
    (727.416, 3.29, None),
    (31.747, 5.11, (1.8061, 40.9)),
    (66.762, 2.0, None),
    (130.32, 1.5, (1.80518, 25.4)),  # 5
    (26.047, 5.415, None),
    (0.0, 5.415, None),  # 7: stop
    (-24.94, 1.8, (1.68893, 31.1)),
    (-403.219, 5.26, (1.744, 44.7)),
    (-34.018, 0.15, None),  # 10
    (244.668, 4.15, (1.72, 42)),
    (-57, 2.5, None),
    (-1351.297, 3.31, (1.80518, 25.4)),
    (-68.597, 4.65, None),
    (-55.555, 1.5, (1.8061, 40.9)),  # 15
    (46.035, 11.41, None),
    (51.387, 5.52, (1.51633, 64.1)),
    (-370, 47.1644, None),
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
