"""US5325234A/example-3: telephoto lens, 9 elements, 194.99 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # the stop is behind it, no result depends on that
EPD = 194.99 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (118.908, 7.95, (1.48749, 70.2)),  # 1
    (-2636.865, 0.2, None),
    (51.123, 11.52, (1.497, 81.6)),
    (164.776, 0.93, None),
    (43.35, 9.06, (1.497, 81.6)),  # 5
    (91.353, 1.32, None),
    (136.23, 2.5, (1.60342, 38)),
    (30.814, 22.85, None),
    (85.131, 3.82, (1.48749, 70.2)),
    (221.111, 4.68, None),  # 10: stop
    (1222.499, 5.08, (1.7495, 35.3)),
    (-41.415, 2.0, (1.7, 48.1)),
    (41.415, 25.0, None),
    (-45.697, 2.0, (1.80518, 25.4)),
    (-60.076, 5.67, None),  # 15
    (92.618, 4.43, (1.54072, 47.2)),
    (-92.618, 67.5, None),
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
