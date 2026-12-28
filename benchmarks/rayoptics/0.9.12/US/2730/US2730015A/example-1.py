"""US2730015A/example-1: camera lens, 6 elements, 1 mm, f/4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 4.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.22544, 0.0218, (1.69842, 30.1)),  # 1
    (0.1923, 0.01574, None),
    (0.24219, 0.04238, (1.62094, 60.2)),
    (-1.57425, 0.01274, (1.52584, 51.3)),
    (0.28821, 0.06977, None),  # 5
    (0.0, 0.0598, None),  # 6: stop
    (-0.28821, 0.01274, (1.52584, 51.3)),
    (1.57425, 0.04238, (1.62094, 60.2)),
    (-0.24219, 0.02422, None),
    (-0.16106, 0.0218, (1.5325, 46.2)),  # 10
    (-0.18237, 0.8508, None),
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
