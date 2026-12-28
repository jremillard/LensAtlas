"""US3997247A/example-11: camera lens, 8 elements, 1 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 5.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.76434, 0.128618, (1.64769, 33.86)),  # 1
    (0.73737, 0.257982, None),
    (2.52384, 0.04478, (1.51454, 54.68)),
    (0.59413, 0.77295, None),
    (0.7268, 0.446554, (1.71736, 29.52)),  # 5
    (0.28117, 0.114189, (1.713, 53.85)),
    (-1.45017, 0.05063, None),
    (0.0, 0.024998, None),  # 8: stop
    (-0.8333, 0.039307, (1.54883, 45.43)),
    (0.27124, 0.183846, (1.61772, 49.78)),  # 10
    (-0.23152, 0.246538, (1.713, 53.85)),
    (-0.70115, 0.297288, None),
    (-0.36167, 0.137325, (1.4645, 65.7)),
    (-0.85768, 0.35027, None),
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
