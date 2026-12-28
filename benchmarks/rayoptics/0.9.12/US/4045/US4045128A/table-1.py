"""US4045128A/table-1: camera lens, 6 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (68.8306, 3.625, (1.48749, 70.1)),  # 1
    (-32.7526, 2.234, None),
    (-28.0632, 1.25, (1.8061, 40.9)),
    (-258.3399, 0.125, None),
    (40.9645, 3.25, (1.48749, 70.1)),  # 5
    (-55.6211, 18.11, None),
    (0.0, 6.895, None),  # 7: stop
    (8.5369, 1.25, (1.58913, 61.1)),
    (7.6866, 2.25, None),
    (36.3034, 0.75, (1.7552, 27.5)),  # 10
    (108.9485, 0.625, (1.713, 53.9)),
    (19.0641, 39.6446, None),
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
