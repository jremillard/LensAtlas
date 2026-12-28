"""US6078435A/embodiment-2: zoom lens, 8 elements, 55 mm, f/4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 55 / 4.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (120.732, 3.52, (1.57501, 41.5)),  # 1
    (6072.068, 0.1, None),
    (74.525, 1.8, (1.8061, 40.9)),
    (19.698, 7.14, None),
    (-1323.476, 1.6, (1.51633, 64.1)),  # 5
    (34.825, 3.31, None),
    (29.618, 3.44, (1.78472, 25.7)),
    (62.443, 9.73, None),
    (0.0, 1.07, None),  # 9: stop
    (38.665, 3.5, (1.62299, 58.2)),  # 10
    (-84.099, 0.1, None),
    (19.266, 4.0, (1.53172, 48.9)),
    (130.704, 0.65, None),
    (-116.615, 7.0, (1.71736, 29.5)),
    (17.282, 3.8, None),  # 15
    (154.509, 3.5, (1.51633, 64.1)),
    (-29.124, 70.06, None),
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
