"""US6384975B1/example-1: telephoto lens, 12 elements, 133.82 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 133.82 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (78.98, 6.0, (1.51633, 64.2)),  # 1
    (7666.28, 0.2, None),
    (68.62, 5.5, (1.51633, 64.2)),
    (606.3, 0.2, None),
    (61.94, 8.0, (1.51633, 64.2)),  # 5
    (-420.18, 2.0, (1.80518, 25.4)),
    (81.18, 20.0, None),
    (307.55, 3.0, (1.80518, 25.4)),  # 8: stop
    (-114.08, 1.5, (1.7725, 49.6)),
    (49.9, 13.0, None),  # 10
    (272.59, 3.0, (1.76182, 26.5)),
    (-40.5, 1.3, (1.51742, 52.4)),
    (64.23, 1.5, None),
    (-119.76, 1.3, (1.7725, 49.6)),
    (46.25, 4.0, None),  # 15
    (99.04, 3.0, (1.7725, 49.6)),
    (-126.36, 0.2, None),
    (59.37, 5.0, (1.7725, 49.6)),
    (-42.57, 1.3, (1.80518, 25.4)),
    (736.42, 50.68, None),  # 20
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
