"""US2130760A/example-1: camera lens, 8 elements, 0.99 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.99 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.6921, 0.082, (1.613, 59.3)),  # 1
    (2.632, 0.001, None),
    (0.385, 0.062, (1.621, 60.4)),
    (0.6985, 0.04, (1.576, 41.4)),
    (0.201, 0.054, (1.621, 60.4)),  # 5
    (0.25, 0.08, None),
    (0.0, 0.08, None),  # 7: stop
    (-0.289, 0.054, (1.621, 60.4)),
    (-0.2132, 0.04, (1.576, 41.4)),
    (-5, 0.045, (1.623, 56.4)),  # 10
    (-0.4071, 0.001, None),
    (2.632, 0.06, (1.623, 56.4)),
    (-0.8862, 0.704, None),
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
