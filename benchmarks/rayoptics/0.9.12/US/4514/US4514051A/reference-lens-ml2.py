"""US4514051A/reference-lens-ml2: camera lens, 6 elements, 51.6 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 51.6 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (41, 4.6, (1.79631, 40.8)),  # 1
    (197.9, 0.1, None),
    (21.4, 4.7, (1.78797, 47.5)),
    (32.6, 1.0, None),
    (51, 1.1, (1.74, 28.2)),  # 5
    (16.2, 7.9, None),
    (0.0, 5.2, None),  # 7: stop
    (-16.5, 1.3, (1.74, 28.2)),
    (-100, 5.4, (1.74443, 49.5)),
    (-20.64, 0.1, None),  # 10
    (204.3, 3.45, (1.79631, 40.8)),
    (-49.65, 37.60538, None),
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
