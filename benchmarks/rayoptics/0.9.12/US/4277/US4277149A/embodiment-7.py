"""US4277149A/embodiment-7: camera lens, 6 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.833, 0.065, (1.781, 44.5)),  # 1
    (7.3944, 0.0025, None),
    (0.4323, 0.0745, (1.7495, 50.1)),
    (0.6501, 0.03, None),
    (1.5467, 0.026, (1.7006, 30.1)),  # 5
    (0.3432, 0.09698, None),
    (0.0, 0.10622, None),  # 7: stop
    (-0.2891, 0.026, (1.6398, 35.3)),
    (-1.6219, 0.085, (1.7545, 50.1)),
    (-0.3926, 0.0025, None),  # 10
    (13.83, 0.066, (1.6968, 55.5)),
    (-0.728, 0.8014, None),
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
