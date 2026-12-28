"""US2600610A/example-1: camera lens, 7 elements, 100 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (74.44, 9.5, (1.693, 43)),  # 1
    (443.4, 0.3, None),
    (36.99, 11.9, (1.6929, 52.4)),
    (78.85, 7.75, (1.4875, 70)),
    (-804.6, 1.8, (1.7229, 28.5)),  # 5
    (24.06, 10.9, None),
    (0.0, 4.0, None),  # 7: stop
    (0.0, 4.8, (1.5112, 50.9)),
    (57.47, 19.5, (1.6666, 48.4)),
    (-22.41, 5.0, (1.6072, 56.7)),  # 10
    (-102.8, 43.6978, None),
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
