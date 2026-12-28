"""US9746658B2/example-1: microscope objective, 20 elements, 9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 9 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (53.4597, 1.0, (1.63779, 42.41)),  # 1: stop
    (663.5991, 1.0, (1.49702, 81.54)),
    (15.6607, 5.025, None),
    (-34.8878, 1.0, (1.49702, 81.54)),
    (-290.9229, 25.089, None),  # 5
    (199.8224, 5.43, (1.63779, 42.41)),
    (-74.7972, 4.144, None),
    (31.7625, 6.884, (1.73806, 32.26)),
    (162.4849, 1.891, (1.48751, 70.23)),
    (23.7887, 5.818, None),  # 10
    (1706.2591, 1.0, (1.67305, 38.15)),
    (42.001, 0.624, None),
    (50.4634, 7.731, (1.43876, 94.93)),
    (-30.4321, 0.1, None),
    (-33.4896, 1.0, (1.63779, 42.41)),  # 15
    (-101.8945, 0.2, None),
    (94.5855, 11.485, (1.43876, 94.93)),
    (-20.2794, 1.3, (1.63779, 42.41)),
    (-50.1825, 0.1, None),
    (42.322, 8.018, (1.43876, 94.93)),  # 20
    (-72.956, 1.5, (1.63779, 42.41)),
    (30.8526, 14.308, (1.43876, 94.93)),
    (-35.2415, 0.1, None),
    (28.6925, 4.018, (1.49702, 81.54)),
    (55.9945, 0.838, (1.63779, 42.41)),  # 25
    (40.7739, 0.1, None),
    (16.352, 5.361, (1.603, 65.44)),
    (28.201, 1.043, (1.63779, 42.41)),
    (23.7081, 0.1, None),
    (16.9951, 4.612, (1.603, 65.44)),  # 30
    (17.8211, 10.09, (1.883, 40.76)),
    (12.2481, 1.942, None),
    (0.0, 0.15, (1.521, 56.02)),
    (0.0, 0.0008, None),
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
