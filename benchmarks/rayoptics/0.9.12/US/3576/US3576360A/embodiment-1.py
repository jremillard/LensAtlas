"""US3576360A/embodiment-1: camera lens, 9 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 100 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (129.722, 5.833, (1.56883, 56)),  # 1
    (71.111, 12.222, None),
    (138.889, 5.833, (1.54814, 45.9)),
    (73.333, 24.444, None),
    (107.778, 23.611, (1.80411, 46.4)),  # 5
    (-116.667, 44.444, (1.50137, 56.5)),
    (432.031, 3.839, None),
    (0.0, 18.383, None),  # 8: stop
    (-74.194, 12.222, (1.80411, 46.4)),
    (-52.778, 2.778, (1.7847, 26.1)),  # 10
    (515.056, 4.722, None),
    (-314.667, 11.111, (1.7725, 49.5)),
    (-87.5, 0.139, None),
    (-2777.778, 10.556, (1.7725, 49.5)),
    (-151.25, 0.139, None),  # 15
    (291.669, 9.444, (1.713, 53.9)),
    (-304.097, 106.44, None),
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
