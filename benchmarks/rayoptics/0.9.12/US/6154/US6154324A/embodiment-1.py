"""US6154324A/embodiment-1: camera lens, 9 elements, 123.09 mm, f/3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 123.09 / 3.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (64.35, 5.28, (1.7859, 44.2)),  # 1
    (163.546, 4.44, None),
    (30.938, 5.93, (1.618, 63.4)),
    (59.5, 2.1, (1.54072, 47.2)),
    (19.92, 15.72, None),  # 5
    (-6450, 3.64, (1.48749, 70.2)),
    (-44.59, 3.32, None),
    (-24.14, 3.92, (1.64769, 33.8)),
    (-2559.81, 8.3, (1.734, 51.5)),
    (-28.36, 1.5, None),  # 10
    (0.0, 2.5, None),  # 11: stop
    (242.198, 2.1, (1.7725, 49.6)),
    (57.5, 2.35, None),
    (315.412, 2.3, (1.6779, 55.3)),
    (98.849, 16.03, None),  # 15
    (94.754, 5.0, (1.7859, 44.2)),
    (-540, 76.0037, None),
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
