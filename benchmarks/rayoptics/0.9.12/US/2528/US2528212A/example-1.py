"""US2528212A/example-1: camera lens, 7 elements, 1 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 1.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.7928, 0.1038, (1.6915, 55)),  # 1
    (2.9671, 0.0021, None),
    (0.5066, 0.1405, (1.6915, 55)),
    (-2.9671, 0.0519, (1.6226, 39.5)),
    (0.7928, 0.0415, None),  # 5
    (-2.9671, 0.0415, (1.6535, 33.5)),
    (0.3313, 0.077, None),
    (0.0, 0.03, None),  # 8: stop
    (0.9957, 0.1558, (1.6915, 55)),
    (-0.2885, 0.0415, (1.5736, 52)),  # 10
    (0.8116, 0.0104, None),
    (0.7645, 0.0935, (1.7181, 48.1)),
    (-2.0087, 0.5263, None),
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
