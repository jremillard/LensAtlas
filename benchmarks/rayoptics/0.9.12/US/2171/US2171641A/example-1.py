"""US2171641A/example-1: camera lens, 7 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.578, 0.108, (1.564, 61)),  # 1
    (5.24, 0.003, None),
    (0.31, 0.108, (1.62, 60)),
    (0.693, 0.042, (1.673, 32)),
    (0.218, 0.113, None),  # 5
    (0.0, 0.08, None),  # 6: stop
    (-0.33, 0.069, (1.592, 58)),
    (-0.227, 0.031, (1.533, 49)),
    (5.71, 0.008, None),
    (-12.3, 0.058, (1.62, 60)),  # 10
    (-0.539, 0.003, None),
    (1.101, 0.081, (1.62, 60)),
    (-1.348, 0.525, None),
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
