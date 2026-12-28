"""US2784643A/example-1: camera lens, 6 elements, 1 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.7505, 0.09002, (1.71785, 47.9)),  # 1
    (2.70684, 0.001, None),
    (0.39269, 0.16507, (1.6662, 48.7)),
    (0.0, 0.01996, (1.67197, 32.3)),
    (0.25649, 0.1473, None),  # 5
    (0.0, 0.09262, None),  # 6: stop
    (-0.3187, 0.07026, (1.67197, 32.3)),
    (0.0, 0.08982, (1.71785, 47.9)),
    (-0.43515, 0.001, None),
    (2.21163, 0.07984, (1.6662, 48.7)),  # 10
    (-0.88794, 0.6121, None),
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
