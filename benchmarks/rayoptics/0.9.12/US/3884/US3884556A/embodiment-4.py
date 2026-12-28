"""US3884556A/embodiment-4: camera lens, 8 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.9929, 0.2032, (1.7234, 38)),  # 1
    (2.9465, 0.0041, None),
    (1.7084, 0.061, (1.6228, 57.1)),
    (0.4157, 0.1557, None),
    (1.3437, 0.061, (1.713, 54)),  # 5
    (0.4614, 0.1642, None),
    (0.8417, 0.3711, (1.6141, 55)),
    (-1.8323, 0.02837, None),
    (0.0, 0.07443, None),  # 9: stop
    (-4.5279, 0.2536, (1.7618, 27.1)),  # 10
    (-0.4098, 0.0549, (1.8052, 25.4)),
    (2.378, 0.05, None),
    (-2.3062, 0.1016, (1.618, 63.4)),
    (-0.6202, 0.0061, None),
    (39.7139, 0.0976, (1.618, 63.4)),  # 15
    (-1.1628, 1.5318, None),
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
