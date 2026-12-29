"""US2601592A/example-1: camera lens, 6 elements, 1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.2421, 0.06, (1.657, 50.8)),  # 1
    (0.5507, 0.035, None),
    (0.5, 0.03, (1.6258, 35.7)),
    (0.1702, 0.024, None),
    (0.2967, 0.03, (1.6134, 59.3)),  # 5
    (0.5025, 0.0365, None),
    (0.0, 0.0365, None),  # 7: stop
    (-0.9009, 0.023, (1.6098, 58.3)),
    (-0.4, 0.026, None),
    (-0.197, 0.03, (1.6132, 36.9)),  # 10
    (-0.8547, 0.03, None),
    (-0.9091, 0.05, (1.657, 50.8)),
    (-0.242, 0.7779, None),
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
