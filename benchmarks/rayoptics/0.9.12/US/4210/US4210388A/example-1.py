"""US4210388A/example-1: wide-angle lens, 11 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 100 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (205.67, 18.6, (1.639, 44.9)),  # 1
    (529.3, 0.6, None),
    (101.53, 6.28, (1.734, 51.5)),
    (52.977, 23.26, None),
    (227.95, 5.63, (1.7725, 49.6)),  # 5
    (62.233, 10.7, None),
    (640.47, 15.86, (1.61659, 36.6)),
    (0.0, 3.26, None),
    (0.0, 23.26, (1.61659, 36.6)),
    (-2015.3, 0.47, None),  # 10
    (110.65, 6.98, (1.6968, 55.5)),
    (68.419, 36.28, (1.5934, 34.8)),
    (-170.19, 2.21, None),
    (0.0, 15.46, None),  # 14: stop
    (-1046.5, 17.58, (1.72, 43.7)),  # 15
    (-88.372, 6.98, (1.84666, 23.9)),
    (212.47, 10.0, None),
    (-232.47, 13.95, (1.713, 53.9)),
    (-88.093, 0.47, None),
    (459.95, 13.95, (1.72, 50.2)),  # 20
    (-199.86, 177.3445, None),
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
