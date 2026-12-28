"""US6580568B2/embodiment-1: telephoto lens, 7 elements, 292.35 mm, f/5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 292.35 / 5.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (100.7, 7.85, (1.48749, 70.2)),  # 1
    (-249.207, 0.3, None),
    (65.656, 8.22, (1.497, 81.6)),
    (-4951.776, 0.99, None),
    (-355.189, 3.1, (1.66998, 39.3)),  # 5
    (85.68, 30.51, None),
    (535.1, 2.6, (1.65412, 39.7)),
    (50.46, 9.63, None),
    (58, 3.81, (1.80518, 25.4)),
    (95, 20.25, None),  # 10
    (0.0, 1.5, None),  # 11: stop
    (2639.805, 4.44, (1.56732, 42.8)),
    (-75.123, 33.84, None),
    (-54.636, 2.3, (1.834, 37.2)),
    (-118.5, 116.6632, None),  # 15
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
