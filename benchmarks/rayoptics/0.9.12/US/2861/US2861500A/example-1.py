"""US2861500A/example-1: camera lens, 6 elements, 100 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # the stop is behind it, no result depends on that
EPD = 100 / 1.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (108.38, 19.2, (1.62056, 60)),  # 1
    (-200.12, 0.115, None),
    (-199.89, 6.6, (1.61999, 36.4)),
    (220.4, 0.666, None),
    (72.02, 16.658, (1.62056, 60)),  # 5
    (108.38, 0.573, None),
    (47.96, 16.658, (1.65833, 51)),
    (108.38, 4.477, None),
    (371.46, 11.14, (1.75524, 27.6)),
    (30.74, 16.658, None),  # 10: stop
    (56.7, 8.901, (1.74414, 45)),
    (-199.89, 36.2824, None),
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
