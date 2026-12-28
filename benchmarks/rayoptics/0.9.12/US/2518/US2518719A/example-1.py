"""US2518719A/example-1: camera lens, 4 elements, 100 mm, f/6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 100 / 6.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.1, 4.78, (1.611, 57.2)),  # 1
    (47.5, 0.63, None),
    (19.4, 2.15, (1.649, 33.8)),
    (14, 5.0, None),
    (0.0, 7.5, None),  # 5: stop
    (-18.5, 1.99, (1.649, 33.8)),
    (-33.7, 0.8, None),
    (-69.3, 6.36, (1.611, 58.8)),
    (-21.7, 90.25, None),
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
