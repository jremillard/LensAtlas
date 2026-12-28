"""US2721499A/example-2: wide-angle lens, 8 elements, 100 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 100 / 4.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (109.14, 3.7, (1.5038, 66.7)),  # 1
    (52.63, 13.2, None),
    (110.25, 3.7, (1.48697, 70.3)),
    (50.72, 35.0, None),
    (56.24, 29.3, (1.7205, 50.3)),  # 5
    (25.37, 13.3, (1.60739, 59.5)),
    (-194.92, 1.305, None),
    (0.0, 3.395, None),  # 8: stop
    (-252.7, 2.8, (1.56993, 57.5)),
    (30.59, 23.7, (1.625, 53.3)),  # 10
    (-25.51, 18.2, (1.71966, 29.3)),
    (-57.38, 39.0, None),
    (-40.15, 9.8, (1.642, 58.1)),
    (-102.64, 49.36, None),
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
print(json.dumps(out))
