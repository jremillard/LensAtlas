"""US2466424A/example-1: camera lens, 7 elements, 100 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 4.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.6, 6.2, (1.62, 60.3)),  # 1
    (103.6, 2.7, None),
    (31.9, 6.0, (1.697, 56.1)),
    (150, 4.2, (1.575, 41.4)),
    (22.2, 7.8, None),  # 5
    (0.0, 4.0, None),  # 6: stop
    (-30, 4.1, (1.575, 41.4)),
    (184.2, 6.3, (1.638, 55.5)),
    (-42.6, 0.65, None),
    (0.0, 5.5, (1.744, 45.8)),  # 10
    (-33.9, 2.1, (1.605, 38)),
    (-123.8, 75.8, None),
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
