"""US5438455A/embodiment-1: camera lens, 10 elements, 392.007 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 392.007 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (198.753, 19.7, (1.49782, 82.6)),  # 1
    (-543.38, 0.1, None),
    (165.419, 16.7, (1.49782, 82.6)),
    (-2363.7, 3.3, None),
    (-810.41, 6.5, (1.7495, 35.2)),  # 5
    (369.129, 71.3, None),
    (155.231, 4.5, (1.6968, 55.6)),
    (61.012, 17.5, (1.59319, 67.9)),
    (286.104, 8.2485, None),
    (-308.425, 4.5, (1.5168, 64.1)),  # 10
    (121.973, 10.35912, None),
    (0.0, 9.44088, None),  # 12: stop
    (-283.082, 7.0, (1.84666, 23.8)),
    (-84.3, 4.0, (1.53172, 49.1)),
    (97.213, 23.0326, None),  # 15
    (138.856, 10.2, (1.49782, 82.6)),
    (-80.085, 5.0, (1.68893, 31.1)),
    (-130.842, 46.34, None),
    (0.0, 2.0, (1.5168, 64.1)),
    (0.0, 104.5069, None),  # 20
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
