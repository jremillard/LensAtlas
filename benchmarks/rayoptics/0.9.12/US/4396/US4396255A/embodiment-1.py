"""US4396255A/embodiment-1: camera lens, 6 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.072, 0.07, (1.72, 50.25)),  # 1
    (5.078, 0.002, None),
    (0.464, 0.033, (1.60729, 49.29)),
    (0.287, 0.043, None),
    (0.306, 0.089, (1.6825, 44.65)),  # 5
    (0.344, 0.116, None),
    (0.0, 0.119, None),  # 7: stop
    (-0.327, 0.024, (1.76182, 26.55)),
    (-2.525, 0.008, None),
    (-1.446, 0.116, (1.726, 53.56)),  # 10
    (-0.387, 0.002, None),
    (4.976, 0.097, (1.757, 47.87)),
    (-0.826, 0.918, None),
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
