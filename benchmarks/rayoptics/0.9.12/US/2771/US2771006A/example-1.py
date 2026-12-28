"""US2771006A/example-1: camera lens, 6 elements, 100 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 1.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (93.32, 11.32, (1.7169, 47.8)),  # 1
    (358.32, 0.4, None),
    (46.32, 20.0, (1.6444, 47.9)),
    (0.0, 2.0, (1.5892, 41)),
    (28.68, 14.0, None),  # 5
    (0.0, 10.0, None),  # 6: stop
    (-41.32, 6.0, (1.7618, 26.5)),
    (60.8, 22.0, (1.7449, 44.7)),
    (-55, 13.0, None),
    (90.2, 16.0, (1.7169, 47.8)),  # 10
    (-212.6, 56.1185, None),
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
