"""US3506337A/table-1: zoom lens, 11 elements, 85 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 85 / 4.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-3000, 1.5, (1.6668, 33.1)),  # 1
    (91.64, 1.5, None),
    (101.2, 4.5, (1.61405, 55.1)),
    (4545.063, 0.1, None),
    (102, 5.0, (1.6228, 56.9)),  # 5
    (-746.474, 2.0, None),
    (-145, 1.0, (1.51633, 64.1)),
    (127.275, 2.5, None),
    (-350, 1.0, (1.64, 60.2)),
    (43.86, 3.0, (1.74077, 27.7)),  # 10
    (104.599, 68.5, None),
    (-50, 2.0, (1.66446, 35.9)),
    (-72.889, 0.1, None),
    (350, 4.0, (1.51633, 64.1)),
    (-68.458, 0.1, None),  # 15
    (53, 5.3, (1.62041, 60.3)),
    (-152.064, 15.0, None),  # 17: stop
    (-45.2, 2.5, (1.64769, 33.9)),
    (53.698, 18.5, None),
    (1000, 5.0, (1.58913, 61.2)),  # 20
    (-46.238, 111.7386, None),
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
