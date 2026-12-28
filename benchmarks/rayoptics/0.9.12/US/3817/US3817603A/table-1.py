"""US3817603A/table-1: camera lens, 6 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (139.28, 6.99, (1.816, 46.8)),  # 1
    (-16328.5, 0.19, None),
    (44.89, 7.99, (1.816, 46.8)),
    (94.93, 5.17, None),
    (205.55, 4.73, (1.72825, 28.3)),  # 5
    (34.83, 11.23, None),
    (0.0, 7.75, None),  # 7: stop
    (-38.37, 4.82, (1.6668, 33.1)),
    (728.12, 9.01, (1.816, 46.8)),
    (-52.83, 0.19, None),  # 10
    (460.21, 5.53, (1.816, 46.8)),
    (-109.11, 71.5582, None),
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
