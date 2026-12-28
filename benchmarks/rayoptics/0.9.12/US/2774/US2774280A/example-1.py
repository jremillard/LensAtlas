"""US2774280A/example-1: camera lens, 8 elements, 1 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.6253, 0.035, (1.651, 55.8)),  # 1
    (-3.2258, 0.0002, None),
    (0.5102, 0.047, (1.651, 55.8)),
    (-3.3333, 0.03, (1.5263, 51)),
    (0.6452, 0.024, None),  # 5
    (-1.0309, 0.027, (1.6727, 32.2)),
    (0.831, 0.027, None),
    (0.0, 0.02, None),  # 8: stop
    (-1.0309, 0.027, (1.6727, 32.2)),
    (0.831, 0.024, None),  # 10
    (-0.6452, 0.03, (1.5263, 51)),
    (3.3333, 0.047, (1.651, 55.8)),
    (-0.5102, 0.0002, None),
    (2.7027, 0.035, (1.651, 55.8)),
    (-0.6363, 0.8015, None),  # 15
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
