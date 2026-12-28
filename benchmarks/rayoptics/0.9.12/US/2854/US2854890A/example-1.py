"""US2854890A/example-1: camera lens, 7 elements, 1 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.579, 0.097, (1.6584, 50.8)),  # 1
    (1.787, 0.005, None),
    (0.369, 0.079, (1.6584, 50.8)),
    (0.573, 0.032, (1.6987, 30.1)),
    (0.267, 0.1087, None),  # 5
    (0.0, 0.1213, None),  # 6: stop
    (-0.297, 0.055, (1.6204, 60.3)),
    (-0.215, 0.026, (1.575, 41.3)),
    (-3.299, 0.069, (1.6779, 55.3)),
    (-0.422, 0.001, None),  # 10
    (4.25, 0.083, (1.6935, 53.5)),
    (-1.057, 0.6931, None),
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
