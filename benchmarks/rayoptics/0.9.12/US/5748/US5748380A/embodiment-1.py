"""US5748380A/embodiment-1: eyepiece, 7 elements, 10.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 10.5 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-81.4, 1.5, (1.58913, 61.09)),  # 1: stop
    (15.71, 3.0, (1.80458, 25.5)),
    (22.99, 34.1, None),
    (-180, 5.0, (1.62041, 60.14)),
    (-29.5, 0.2, None),  # 5
    (-52.88, 1.5, (1.80458, 25.5)),
    (28.92, 10.0, (1.58913, 61.09)),
    (-30.26, 0.2, None),
    (44, 5.0, (1.62041, 60.14)),
    (-106.43, 0.2, None),  # 10
    (22.06, 4.5, (1.58913, 61.09)),
    (70, 19.7352, None),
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
