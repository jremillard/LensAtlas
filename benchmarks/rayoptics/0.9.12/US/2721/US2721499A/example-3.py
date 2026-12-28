"""US2721499A/example-3: wide-angle lens, 8 elements, 100 mm, f/3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 100 / 3.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (138.19, 3.4, (1.5038, 66.7)),  # 1
    (73.8, 17.8, None),
    (162.28, 3.4, (1.48697, 70.3)),
    (74.64, 56.2, None),
    (76.38, 40.1, (1.7205, 50.3)),  # 5
    (33.62, 18.2, (1.60739, 51)),
    (-267.23, 3.4, None),
    (0.0, 3.0, None),  # 8: stop
    (-346.44, 3.9, (1.56993, 57.5)),
    (41.93, 34.3, (1.625, 59)),  # 10
    (-31.48, 19.6, (1.71966, 29.3)),
    (-76.36, 69.6, None),
    (-55.28, 12.5, (1.642, 58.1)),
    (-93.62, 20.4925, None),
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
