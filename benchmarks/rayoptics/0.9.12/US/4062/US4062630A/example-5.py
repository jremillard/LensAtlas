"""US4062630A/example-5: telephoto lens, 6 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 100 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (58.015, 8.22, (1.717, 48.1)),  # 1
    (311.111, 0.37, None),
    (38.148, 2.74, (1.62606, 39.1)),
    (22.593, 13.26, (1.58913, 61.2)),
    (200, 2.59, None),  # 5
    (0.0, 8.89, (1.74, 28.2)),
    (-34.815, 1.19, (1.71736, 29.5)),
    (22.797, 8.73, None),
    (0.0, 16.38, None),  # 9: stop
    (63.661, 8.89, (1.71736, 29.5)),  # 10
    (624.694, 29.22, None),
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
