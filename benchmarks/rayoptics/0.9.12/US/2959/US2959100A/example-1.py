"""US2959100A/example-1: camera lens, 6 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # the stop is behind it, no result depends on that
EPD = 100 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (193, 4.2, (1.6228, 56.9)),  # 1
    (62.434, 58.0, None),
    (-350, 10.0, (1.62536, 35.6)),
    (-227, 38.5, None),
    (122, 8.5, (1.61272, 58.6)),  # 5
    (-143.716, 0.5, None),
    (58.8, 6.0, (1.62536, 35.6)),
    (105.562, 16.0, None),  # 8: stop
    (-100, 6.6, (1.7552, 27.5)),
    (65.5, 8.0, None),  # 10
    (0.0, 10.0, (1.6172, 54)),
    (-52.344, 125.842, None),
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
