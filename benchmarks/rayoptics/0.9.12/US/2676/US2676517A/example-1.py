"""US2676517A/example-1: camera lens, 8 elements, 1 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.242, 0.065, (1.6134, 59.3)),  # 1
    (0.5714, 0.031, None),
    (0.5405, 0.031, (1.6048, 43.8)),
    (0.1739, 0.02, None),
    (0.2985, 0.04, (1.6134, 59.3)),  # 5
    (-0.8, 0.02, (1.5304, 52)),
    (0.4039, 0.024, None),
    (0.0, 0.024, None),  # 8: stop
    (-0.5794, 0.02, (1.5304, 52)),
    (0.5, 0.036, (1.6134, 56.8)),  # 10
    (-0.3846, 0.02, None),
    (-0.2, 0.031, (1.6048, 43.8)),
    (-0.8333, 0.026, None),
    (-1.0526, 0.055, (1.6134, 59.3)),
    (-0.2447, 0.7747, None),  # 15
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
