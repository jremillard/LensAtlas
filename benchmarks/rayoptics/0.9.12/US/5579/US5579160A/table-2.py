"""US5579160A/table-2: camera lens, 11 elements, 294 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 294 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (96.1521, 9.0, (1.5186, 69.98)),  # 1: stop
    (2192.091, 1.8, None),
    (100.6163, 10.0, (1.49782, 82.52)),
    (-401.9355, 5.4, None),
    (-290.6599, 4.0, (1.75692, 31.62)),  # 5
    (385.4505, 35.6, None),
    (75.9182, 1.9, (1.64, 60.03)),
    (29.0411, 10.0, (1.49782, 82.52)),
    (181.9675, 4.51604, None),
    (-474.9897, 4.7, (1.75692, 31.62)),  # 10
    (-57.5926, 2.5, (1.64, 60.03)),
    (65.5807, 2.2, None),
    (-1460.4334, 2.5, (1.7481, 52.3)),
    (76.1382, 11.67843, None),
    (180.9306, 4.5, (1.4645, 65.77)),  # 15
    (-56.3652, 0.548, None),
    (-45.6832, 6.0, (1.80458, 25.5)),
    (-268.6981, 4.3, None),
    (1546.8469, 4.0, (1.7552, 27.61)),
    (-66.6445, 120.265, None),  # 20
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
