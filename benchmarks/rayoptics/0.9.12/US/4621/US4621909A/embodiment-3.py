"""US4621909A/embodiment-3: camera lens, 7 elements, 51.61 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 51.61 / 1.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.07, 5.3, (1.79668, 45.5)),  # 1
    (184.282, 0.6, None),
    (29.92, 7.15, (1.79631, 41)),
    (50.5, 2.0, None),
    (60.5, 1.0, (1.71736, 29.5)),  # 5
    (17.728, 9.9, None),
    (0.0, 7.7, None),  # 7: stop
    (-17.5, 1.3, (1.7552, 27.6)),
    (1000, 8.45, (1.77279, 49.4)),
    (-28, 0.1, None),  # 10
    (-142, 6.8, (1.77279, 49.4)),
    (-35.94, 0.516, None),
    (92, 3.3, (1.7443, 49.5)),
    (-277.852, 38.049, None),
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
