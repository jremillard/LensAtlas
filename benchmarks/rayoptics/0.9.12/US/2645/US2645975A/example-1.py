"""US2645975A/example-1: camera lens, 6 elements, 1 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.6248, 0.0735, (1.5891, 61.2)),  # 1
    (2.09, 0.0197, None),
    (0.4501, 0.1428, (1.6073, 59.5)),
    (-2.3268, 0.0214, (1.5785, 41.7)),
    (0.2975, 0.07051, None),  # 5
    (0.0, 0.07229, None),  # 6: stop
    (-0.2907, 0.0197, (1.5785, 41.7)),
    (0.9054, 0.1025, (1.6031, 60.7)),
    (-0.3952, 0.002, None),
    (3.0986, 0.0642, (1.6228, 56.9)),  # 10
    (-0.7947, 0.7018, None),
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
