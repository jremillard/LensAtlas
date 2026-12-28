"""US4448497A/embodiment-1: camera lens, 7 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (78.36, 9.8837, (1.79668, 45.5)),  # 1
    (469.477, 0.1938, None),
    (50.297, 9.1085, (1.77279, 49.4)),
    (74.376, 2.9457, None),
    (138.143, 2.3256, (1.6727, 32.2)),  # 5
    (34.326, 15.31, None),
    (0.0, 13.7598, None),  # 7: stop
    (-34.407, 1.938, (1.74, 28.3)),
    (-2906.977, 12.4031, (1.77279, 49.4)),
    (-59.047, 0.3876, None),  # 10
    (-150.021, 8.3333, (1.78797, 47.5)),
    (-57.89, 0.1938, None),
    (284.63, 5.0388, (1.78797, 47.5)),
    (-253.217, 74.1, None),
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
