"""US2601367A/example-1: camera lens, 5 elements, 1 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.625, 0.07, (1.5882, 61.4)),  # 1
    (10, 0.002, None),
    (0.4545, 0.17, (1.5882, 61.4)),
    (0.6667, 0.038, None),
    (-1.8182, 0.06, (1.7181, 48.1)),  # 5
    (-0.3448, 0.035, (1.6502, 33.8)),
    (0.3077, 0.08, None),
    (0.0, 0.08, None),  # 8: stop
    (0.7042, 0.065, (1.6544, 46.2)),
    (-0.9643, 0.5679, None),  # 10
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
