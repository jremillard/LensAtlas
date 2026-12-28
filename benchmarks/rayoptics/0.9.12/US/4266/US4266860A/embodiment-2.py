"""US4266860A/embodiment-2: camera lens, 10 elements, 36 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 36 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (61.849, 8.2, (1.60323, 42.5)),  # 1
    (-1037.164, 0.7, None),
    (1000, 1.5, (1.6779, 55.5)),
    (23.9, 6.8, None),
    (178.734, 1.5, (1.713, 53.9)),  # 5
    (42.672, 5.7, None),
    (34.11, 3.9, (1.59507, 35.6)),
    (81.925, 33.45, None),
    (72.84, 3.5, (1.62041, 60.3)),
    (-72.84, 1.0, (1.80518, 25.5)),  # 10
    (-144.173, 0.1, None),
    (0.0, 0.1, None),  # 12: stop
    (26.644, 4.9, (1.51118, 50.9)),
    (246, 0.1, None),
    (20.743, 4.5, (1.5168, 64.2)),  # 15
    (27.99, 3.9, None),
    (-370.855, 1.5, (1.80518, 25.5)),
    (18.7, 5.2, None),
    (64.66, 3.8, (1.64831, 33.8)),
    (-39.168, 43.7, None),  # 20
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
