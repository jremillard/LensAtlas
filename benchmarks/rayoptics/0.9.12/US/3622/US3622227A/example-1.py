"""US3622227A/example-1: camera lens, 9 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1 / 2.8

ROWS = [  # radius (0 is flat), thickness, index
    (2.5, 0.1125, 1.62041),  # 1
    (0.8958, 0.2625, None),
    (3.75, 0.2292, 1.62041),
    (-3.75, 0.0042, None),
    (1.25, 0.1125, 1.62041),  # 5
    (0.4583, 0.4083, None),
    (1.0521, 0.1667, 1.62004),
    (-0.7742, 0.125, 1.51823),
    (-1.4542, 0.04167, None),
    (0.0, 0.06253, None),  # 10: stop
    (-3.5417, 0.2208, 1.7847),
    (1.35, 0.0979, None),
    (-5, 0.0417, 1.7847),
    (1.1729, 0.225, 1.62041),
    (-0.8333, 0.0042, None),  # 15
    (8, 0.1458, 1.744),
    (-1.9423, 1.5597, None),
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
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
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
