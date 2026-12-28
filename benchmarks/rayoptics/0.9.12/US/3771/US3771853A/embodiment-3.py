"""US3771853A/embodiment-3: zoom lens, 11 elements, 28.85 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 28.85 / 4.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (52.201, 2.0, (1.52, 70.1)),  # 1
    (28.743, 11.5, None),
    (-744.562, 4.2, (1.80411, 46.4)),
    (-70.591, 1.3, (1.44628, 67.2)),
    (29.871, 30.3905, None),  # 5
    (39.507, 4.5, (1.61117, 55.8)),
    (-32.141, 1.1, (1.8411, 43.3)),
    (-65.335, 0.1, None),
    (18.809, 3.0, (1.54072, 47.2)),
    (60.333, 4.0, None),  # 10
    (0.0, 0.8, None),  # 11: stop
    (-117.506, 1.7, (1.6968, 55.6)),
    (-19.07, 1.0, (1.80454, 39.5)),
    (19.373, 1.0864, None),
    (889.704, 0.7, (1.72825, 28.3)),  # 15
    (22.348, 2.4, (1.8411, 43.3)),
    (-53.729, 0.5, None),
    (-55, 4.8, (1.76684, 46.6)),
    (-24.222, 37.768, None),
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
