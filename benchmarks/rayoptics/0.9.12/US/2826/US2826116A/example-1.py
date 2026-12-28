"""US2826116A/example-1: camera lens, 5 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.448, 0.04, (1.6584, 50.8)),  # 1
    (1.425, 0.003, None),
    (0.314, 0.074, (1.6676, 41.9)),
    (0.638, 0.026, None),
    (0.849, 0.027, (1.74, 28.2)),  # 5
    (0.201, 0.101, None),
    (0.0, 0.08, None),  # 7: stop
    (-0.239, 0.019, (1.6645, 35.9)),
    (-0.368, 0.003, None),
    (-3.551, 0.096, (1.6935, 53.5)),  # 10
    (-0.328, 0.738, None),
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
