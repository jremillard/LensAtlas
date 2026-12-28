"""US4009945A/table-1: microscope objective, 9 elements, 3.107 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 3.107 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (23.79, 3.5, 1.53604),  # 1: stop
    (-8.024, 1.0, 1.59167),
    (0.0, 7.3, None),
    (-80.49, 1.0, 1.51),
    (11.077, 16.0, None),  # 5
    (13.164, 3.2, 1.48772),
    (-5.54, 1.0, 1.61771),
    (-64.735, 2.1, None),
    (6.3, 4.15, 1.48772),
    (-5.95, 1.0, 1.67764),  # 10
    (319.38, 0.4, None),
    (3.701, 1.92, 1.48772),
    (14.79, 0.1, None),
    (1.885, 2.26, 1.694),
    (1.14, 0.3337, None),  # 15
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
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
print(json.dumps(out))
