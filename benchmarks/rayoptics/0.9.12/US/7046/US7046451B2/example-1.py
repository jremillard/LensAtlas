"""US7046451B2/example-1: microscope objective, 15 elements, 3.33 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.33 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.342, 3.4, (1.84666, 23.8)),  # 1: stop
    (-20.8, 1.0, (1.7725, 49.6)),
    (6.584, 4.45, None),
    (-5.9, 2.65, (1.804, 46.6)),
    (48.082, 6.1, (1.603, 65.4)),  # 5
    (-9.002, 0.15, None),
    (-21.365, 1.0, (1.65412, 39.7)),
    (129.879, 4.1, (1.43385, 95.2)),
    (-17, 0.89, None),
    (103.612, 5.6, (1.43385, 95.2)),  # 10
    (-16.2, 1.0, (1.65412, 39.7)),
    (-34.108, 0.15, None),
    (17.778, 10.4, (1.43385, 95.2)),
    (-17, 1.0, (1.72047, 34.7)),
    (-331.735, 0.15, None),  # 15
    (15.9, 11.0, (1.56907, 71.3)),
    (-16.326, 1.0, (1.62004, 36.3)),
    (38.045, 0.15, None),
    (8.761, 5.0, (1.5924, 68.3)),
    (23.274, 0.1, None),  # 20
    (3.827, 3.85, (2.0033, 28.3)),
    (2.243, 0.75, (1.51823, 58.9)),
    (0.0, 0.1996, None),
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
