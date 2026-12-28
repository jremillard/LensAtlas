"""US4046459A/table-2: camera lens, 7 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.3064, 0.0632, (1.61117, 55.9)),  # 1
    (0.6109, 0.3152, None),
    (3.7622, 0.0526, (1.60729, 49.3)),
    (0.7757, 0.21, None),
    (1.7619, 0.1053, (1.72342, 38)),  # 5
    (-9.1853, 0.15, None),
    (1.084, 0.3627, (1.60311, 60.7)),
    (-1.3336, 0.0745, None),
    (0.0, 0.2165, None),  # 9: stop
    (-0.6365, 0.0351, (1.74077, 27.8)),  # 10
    (1.8877, 0.0491, None),
    (-2.563, 0.0947, (1.6935, 53.3)),
    (-0.6112, 0.007, None),
    (-26.827, 0.0912, (1.6935, 53.3)),
    (-1.1736, 1.2807, None),  # 15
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
