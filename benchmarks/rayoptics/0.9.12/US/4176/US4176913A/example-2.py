"""US4176913A/example-2: camera lens, 10 elements, 200 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 200 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (200, 14.0, (1.50032, 81.9)),  # 1
    (-540, 0.3, None),
    (112.869, 15.5, (1.50032, 81.9)),
    (-600, 0.65, None),
    (-480, 5.0, (1.7552, 27.5)),  # 5
    (431.735, 41.201, None),
    (-386, 7.5, (1.79504, 28.4)),
    (-125, 2.6, (1.4645, 65.8)),
    (286.185, 21.5, None),
    (-161.181, 3.4, (1.4645, 65.8)),  # 10
    (67.815, 22.912, None),
    (171, 6.5, (1.6935, 53.6)),
    (-131.975, 2.0, None),
    (-213, 2.0, (1.59507, 35.6)),
    (61, 11.0, (1.6968, 55.6)),  # 15
    (-193.237, 11.1, None),
    (0.0, 10.9, None),  # 17: stop
    (-130, 3.0, (1.4645, 65.8)),
    (-311.705, 63.5967, None),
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
