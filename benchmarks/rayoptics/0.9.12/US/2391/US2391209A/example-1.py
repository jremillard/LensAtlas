"""US2391209A/example-1: camera lens, 6 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.581, 0.0689, (1.644, 48.3)),  # 1
    (1.841, 0.003, None),
    (0.3802, 0.1023, (1.644, 48.3)),
    (-1.607, 0.0304, (1.621, 36.1)),
    (0.2597, 0.0785, None),  # 5
    (0.0, 0.0785, None),  # 6: stop
    (-0.2947, 0.0304, (1.651, 33.5)),
    (2.666, 0.0901, (1.644, 48.3)),
    (-0.3684, 0.003, None),
    (6.33, 0.0608, (1.644, 48.3)),  # 10
    (-0.8568, 0.7124, None),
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
