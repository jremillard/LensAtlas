"""US7636205B2/example-1: wide-angle lens, 4 elements, 3.58 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.58 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-14.63, 0.65, (1.56883, 56.3)),  # 1
    (12.251, 0.2, None),
    (5.013, 1.6, (1.84666, 23.8)),
    (-75.423, 0.36, None),
    (0.0, 0.22, None),  # 5: stop
    (-3.071, 1.82, (1.83481, 42.7)),
    (-3.001, 0.15, None),
    (4.81, 1.92, (1.83481, 42.7)),
    (12.774, 2.4654, None),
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
