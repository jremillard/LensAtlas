"""US8107174B2/example-2: camera lens, 8 elements, 24.4 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 24.4 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (33.8751, 2.8, (1.603, 65.47)),  # 1
    (74.938, 0.1, None),
    (20.093, 1.0, (1.755, 52.29)),
    (8.3114, 3.8, None),
    (42.9059, 1.0, (1.49782, 82.56)),  # 5
    (14.2223, 4.0, None),
    (19.1522, 3.0, (1.71736, 29.52)),
    (-1286.6968, 1.0, None),
    (43.0642, 5.0, (1.49782, 82.56)),
    (-15.7069, 0.5, None),  # 10
    (0.0, 1.5, None),  # 11: stop
    (-13.6078, 1.0, (1.90366, 31.27)),
    (41.2595, 0.9, None),
    (-25.4888, 2.0, (1.59319, 67.87)),
    (-11.7946, 0.1, None),  # 15
    (485.1036, 3.2, (1.603, 65.47)),
    (-14.7873, 37.998, None),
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
