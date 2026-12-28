"""US2600208A/example-1: telephoto lens, 5 elements, 1 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.4902, 0.078, (1.589, 61.2)),  # 1
    (7.692, 0.001, None),
    (0.3876, 0.14, (1.589, 61.2)),
    (-1.1111, 0.04, (1.667, 35.6)),
    (0.4351, 0.037, None),  # 5
    (-1.8519, 0.027, (1.7, 30.3)),
    (0.3175, 0.04, None),
    (0.0, 0.03, None),  # 8: stop
    (1.1765, 0.057, (1.717, 29.4)),
    (-0.6297, 0.566, None),  # 10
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
