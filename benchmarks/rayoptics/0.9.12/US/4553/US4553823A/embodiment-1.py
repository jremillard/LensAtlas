"""US4553823A/embodiment-1: camera lens, 8 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.4306, 0.0638, (1.7725, 49.6)),  # 1
    (-5.8384, 0.003, None),
    (0.4423, 0.0876, (1.79952, 42.2)),
    (0.8928, 0.0155, None),
    (2.4975, 0.0597, (1.69895, 30.1)),  # 5
    (0.3489, 0.08, None),
    (0.0, 0.0899, None),  # 7: stop
    (-0.3137, 0.0309, (1.6727, 32.1)),
    (-0.8855, 0.0633, (1.7725, 49.6)),
    (-0.4636, 0.0031, None),  # 10
    (-2.2632, 0.0453, (1.7725, 49.6)),
    (-0.5787, 0.0031, None),
    (-1.6914, 0.0329, (1.56873, 63.1)),
    (-0.7423, 0.0252, (1.69895, 30.1)),
    (-0.9305, 0.7543, None),  # 15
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
