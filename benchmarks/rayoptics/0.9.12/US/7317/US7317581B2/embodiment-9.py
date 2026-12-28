"""US7317581B2/embodiment-9: camera lens, 10 elements, 10.36 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 10.36 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (80.388, 1.9, (1.6968, 55.5)),  # 1
    (21, 10.88, None),
    (64, 1.5, (1.7725, 49.6)),
    (15.117, 7.4, None),
    (-141.5, 1.5, (1.883, 40.8)),  # 5
    (24.33, 0.7, None),
    (21.4, 9.7, (1.71736, 29.5)),
    (-15.898, 1.5, (1.883, 40.8)),
    (-76.53, 13.6, None),
    (44.435, 7.0, (1.66998, 39.3)),  # 10
    (-430.16, 1.5, None),
    (0.0, 1.5, None),  # 12: stop
    (33.6, 7.44, (1.497, 81.6)),
    (-11.78, 2.81, (1.883, 40.8)),
    (-28.09, 1.0, None),  # 15
    (-185.512, 2.98, (1.76182, 26.5)),
    (33.66, 0.45, None),
    (85, 2.97, (1.6968, 55.5)),
    (-20.382, 39.63, None),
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
