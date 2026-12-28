"""US7471462B2/embodiment-2: zoom lens, 12 elements, 56.9 mm, f/4.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 56.9 / 4.16

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (80.99515, 4.75045, (1.51633, 64.14)),  # 1
    (-808.56, 0.15, None),
    (77.54341, 2.6, (1.801, 34.97)),
    (41.96489, 5.6768, (1.497, 81.54)),
    (338.8565, 7.19326, None),  # 5
    (-209.128, 1.4, (1.713, 53.87)),
    (19.23569, 3.20257, (1.84666, 23.93)),
    (44.55107, 2.32179, None),
    (-43.5451, 1.1, (1.804, 46.57)),
    (278.5068, 31.47406, None),  # 10
    (52.26289, 2.99623, (1.63854, 55.38)),
    (-95.0852, 0.15, None),
    (47.03856, 2.89978, (1.60311, 60.64)),
    (-231.037, 1.56909, None),
    (0.0, 0.49801, None),  # 15: stop
    (30.2435, 2.78922, (1.48749, 70.23)),
    (226.3014, 0.60067, None),
    (-125.291, 3.02154, (1.84666, 23.78)),
    (49.05197, 11.42731, None),
    (65.37414, 2.01377, (1.834, 37.16)),  # 20
    (23.64292, 8.70092, None),
    (47.7313, 2.36466, (1.68893, 31.07)),
    (-173.907, 52.4531, None),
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
