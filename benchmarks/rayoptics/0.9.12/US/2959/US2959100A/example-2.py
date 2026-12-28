"""US2959100A/example-2: camera lens, 6 elements, 100 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 100 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (350, 4.0, (1.51812, 65.2)),  # 1
    (78.9, 30.0, None),
    (0.0, 7.0, (1.62536, 35.6)),
    (-400, 17.0, None),
    (110.36, 7.0, (1.744, 44.9)),  # 5
    (-590, 0.2, None),
    (62.7, 7.0, (1.69347, 53.5)),
    (140, 2.268, None),
    (0.0, 9.032, None),  # 9: stop
    (-95.4, 5.5, (1.69895, 30)),  # 10
    (53.06, 13.0, None),
    (375, 10.0, (1.6516, 58.5)),
    (-49.984, 102.209, None),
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
