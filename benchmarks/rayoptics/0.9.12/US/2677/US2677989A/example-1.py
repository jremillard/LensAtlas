"""US2677989A/example-1: camera lens, 6 elements, 100 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (43.597, 4.33, (1.6676, 41.9)),  # 1
    (103.826, 0.19, None),
    (30.103, 9.14, (1.7015, 41.1)),
    (113.56, 0.04, None),
    (113.56, 3.46, (1.7552, 27.5)),  # 5
    (19.251, 11.2, None),
    (0.0, 9.998, None),  # 7: stop
    (-21.522, 2.16, (1.5625, 42.8)),
    (-29.051, 0.04, None),
    (-133.027, 9.19, (1.6785, 55.5)),  # 10
    (-21.349, 3.03, (1.5695, 49.2)),
    (-37.551, 69.66, None),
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
