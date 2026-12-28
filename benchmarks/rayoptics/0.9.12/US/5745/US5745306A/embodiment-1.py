"""US5745306A/embodiment-1: camera lens, 11 elements, 294 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 294 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 4.0, (1.5168, 64.1)),  # 1
    (0.0, 0.6, None),
    (173.8655, 12.0, (1.49782, 82.52)),
    (-978.0647, 0.2, None),
    (133.6355, 15.0, (1.49782, 82.52)),  # 5
    (-464.694, 5.0, (1.804109, 46.54)),
    (332.9179, 46.3, None),
    (99.5535, 3.5, (1.744, 45)),
    (55.631, 15.9, (1.49782, 82.52)),
    (-1371.0602, 29.5505, None),  # 10
    (-169.9686, 2.7, (1.5168, 64.1)),
    (67.2847, 4.51, None),
    (-192.9273, 7.0, (1.80384, 33.89)),
    (-43.081, 2.8, (1.58913, 61.09)),
    (83.8867, 19.2807, None),  # 15
    (0.0, 1.7, None),  # 16: stop
    (194.0386, 5.8, (1.518601, 69.98)),
    (-90.9579, 3.1, None),
    (-43.5951, 3.5, (1.79504, 28.56)),
    (-64.7897, 7.6, None),  # 20
    (-175.8037, 6.7, (1.48749, 70.41)),
    (-53.035, 14.5, None),
    (0.0, 7.0, None),
    (0.0, 2.0, (1.5168, 64.1)),
    (0.0, 84.1335, None),  # 25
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
