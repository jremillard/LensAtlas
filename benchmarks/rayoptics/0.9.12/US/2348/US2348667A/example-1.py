"""US2348667A/example-1: camera lens, 7 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.797, 0.0698, (1.644, 48.3)),  # 1
    (0.0, 0.0031, None),
    (0.3874, 0.1037, (1.644, 48.3)),
    (-2.281, 0.0308, (1.579, 41.2)),
    (0.4107, 0.077, None),  # 5
    (-1.081, 0.0308, (1.749, 27.8)),
    (0.3916, 0.02506, None),
    (0.0, 0.02004, None),  # 8: stop
    (-2.053, 0.0308, (1.529, 51.6)),
    (0.4667, 0.1037, (1.644, 48.3)),  # 10
    (-1.466, 0.0031, None),
    (1.222, 0.0821, (1.644, 48.3)),
    (-0.6464, 0.6732, None),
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
