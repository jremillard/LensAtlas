"""US7864452B2/embodiment-1: camera lens, 6 elements, 6.2 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 6.2 / 5.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (137.3, 2.0, (1.651, 55.89)),  # 1
    (19.7, 10.76, None),
    (-64.1, 1.96, (1.651, 55.89)),
    (32.3, 44.0, None),
    (44.5, 3.86, (1.722, 29.25)),  # 5
    (-14, 1.0, (1.836, 42.29)),
    (110.1, 25.5, None),
    (32.2, 2.06, (1.487, 70.09)),  # 8: stop
    (-8.86, 1.0, (1.785, 25.75)),
    (-14.2, 37.9, None),  # 10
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
