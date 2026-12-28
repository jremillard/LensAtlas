"""US4986643A/embodiment-5: telephoto lens, 9 elements, 105 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 105 / 2.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (65.543, 4.2, (1.6935, 53.7)),  # 1
    (2391.236, 1.2, None),
    (32.311, 5.4, (1.717, 48.1)),
    (71.416, 1.8, None),
    (109.137, 1.8, (1.6727, 32.2)),  # 5
    (24.231, 17.52, None),
    (0.0, 5.462, None),  # 7: stop
    (-24.186, 1.8, (1.62588, 35.7)),
    (0.0, 6.6, (1.6935, 53.7)),
    (-34.964, 0.2, None),  # 10
    (720.029, 4.2, (1.6935, 53.7)),
    (-51.038, 3.807, None),
    (-406.62, 3.6, (1.80458, 25.5)),
    (-62.284, 6.1, None),
    (-46.683, 1.5, (1.80454, 39.6)),  # 15
    (52.19, 10.0, None),
    (56.017, 5.3, (1.5168, 64.1)),
    (-153.69, 43.966, None),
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
