"""US3560079A/example-1: camera lens, 7 elements, 1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.7655, 0.126, (1.66446, 35.9)),  # 1
    (2.5053, 0.0019, None),
    (0.5736, 0.1686, (1.6935, 53.4)),
    (12.4041, 0.0329, (1.64831, 33.8)),
    (0.324, 0.1564, None),  # 5
    (0.0, 0.1692, None),  # 6: stop
    (-0.2892, 0.0407, (1.69895, 30.1)),
    (-3.876, 0.1647, (1.713, 53.9)),
    (-0.4535, 0.0039, None),
    (-2.3256, 0.0833, (1.6779, 55.5)),  # 10
    (-0.6357, 0.0019, None),
    (1.5504, 0.062, (1.713, 53.9)),
    (-16.8774, 0.75, None),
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
