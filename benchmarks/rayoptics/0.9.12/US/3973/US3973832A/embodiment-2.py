"""US3973832A/embodiment-2: camera lens, 7 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.9483, 0.08, (1.6214, 61.3)),  # 1
    (0.5452, 0.17, None),
    (1.263, 0.065, (1.6204, 60.3)),
    (0.5736, 0.4145, None),
    (0.9542, 0.31, (1.717, 47.9)),  # 5
    (-1.8101, 0.05656, None),
    (0.0, 0.08354, None),  # 7: stop
    (-5.2127, 0.0767, (1.744, 44.9)),
    (-1.1791, 0.0984, None),
    (-0.6112, 0.1467, (1.7552, 27.6)),  # 10
    (1.7625, 0.0304, None),
    (-2.1584, 0.085, (1.72, 50.3)),
    (-0.5814, 0.0032, None),
    (9.2635, 0.07, (1.6214, 61.3)),
    (-1.82, 1.31, None),  # 15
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
