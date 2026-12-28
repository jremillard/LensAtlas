"""US2259004A/example-1: camera lens, 7 elements, 100 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 100 / 1.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (73.3, 12.77, (1.618, 53.8)),  # 1
    (425.8, 0.56, None),
    (58.8, 5.62, (1.568, 42.7)),
    (33.7, 15.38, (1.637, 55.7)),
    (151.3, 5.17, None),  # 5
    (-303.7, 3.37, (1.672, 32.2)),
    (32.8, 7.61, None),
    (0.0, 7.0, None),  # 8: stop
    (118, 18.36, (1.637, 55.7)),
    (-30.6, 3.37, (1.522, 50.7)),  # 10
    (67.4, 11.23, (1.671, 47)),
    (-125.9, 46.9971, None),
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
