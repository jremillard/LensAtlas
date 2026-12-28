"""US4732459A/embodiment-4: camera lens, 11 elements, 300 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 300 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (443.373, 14.5, (1.49782, 82.3)),  # 1
    (-745.663, 0.5, None),
    (235.41, 21.0, (1.49782, 82.3)),
    (-599.816, 6.85, None),
    (-527.848, 6.0, (1.7495, 35.2)),  # 5
    (473.787, 1.7, None),
    (176.9, 15.0, (1.49782, 82.3)),
    (558.189, 102.701, None),
    (749.672, 8.0, (1.79504, 28.6)),
    (-189.496, 3.65, (1.51454, 54.6)),  # 10
    (125.271, 12.0, None),
    (-148.765, 4.8, (1.4645, 65.8)),
    (97.985, 27.39, None),
    (0.0, 0.998, None),  # 14: stop
    (-1754.216, 1.5, (1.68893, 31.1)),  # 15
    (110, 7.75, (1.6935, 53.8)),
    (-317.94, 2.0, None),
    (169.454, 2.4, (1.69895, 30.1)),
    (113.525, 8.0, (1.6968, 55.6)),
    (-254.06, 112.223, None),  # 20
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
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
