"""US2779239A/example-1: camera lens, 6 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.4329, 0.047, (1.6166, 36.6)),  # 1
    (0.2465, 0.083, (1.697, 54.7)),
    (0.824, 0.002, None),
    (0.29, 0.07, (1.74, 28.2)),
    (0.2021, 0.08321, None),  # 5
    (0.0, 0.10679, None),  # 6: stop
    (-0.209, 0.021, (1.6889, 31.1)),
    (-0.2671, 0.001, None),
    (-1.291, 0.131, (1.6583, 57.1)),
    (-0.246, 0.029, (1.5673, 42.8)),  # 10
    (-0.392, 0.6854, None),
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
