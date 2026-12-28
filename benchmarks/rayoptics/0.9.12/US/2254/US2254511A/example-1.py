"""US2254511A/example-1: camera lens, 8 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (74.4, 9.8, (1.6202, 60.3)),  # 1
    (756.8, 0.24, None),
    (38.16, 11.1, (1.7015, 41.1)),
    (79, 8.4, (1.445, 68.4)),
    (-850, 2.0, (1.7219, 28.1)),  # 5
    (25.45, 8.5, None),
    (0.0, 5.0, None),  # 7: stop
    (-740, 8.0, (1.6385, 55.5)),
    (-80, 1.2, (1.515, 50)),
    (58, 20.0, (1.6689, 48.8)),  # 10
    (-23.6, 2.6, (1.6102, 56.5)),
    (-106.94, 46.0395, None),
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
