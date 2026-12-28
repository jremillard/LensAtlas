"""US2906174A/example-1: camera lens, 6 elements, 100 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (59.35, 7.46, (1.6172, 54)),  # 1
    (203.7, 0.58, None),
    (34.69, 12.1, (1.6228, 56.9)),
    (-889.55, 3.6, (1.62045, 38)),
    (22.85, 6.89, None),  # 5
    (0.0, 6.0, None),  # 6: stop
    (-70.74, 11.53, (1.62041, 60.3)),
    (-32.52, 2.33, None),
    (-22.91, 2.71, (1.54869, 45.4)),
    (110.27, 14.25, (1.63854, 55.5)),  # 10
    (-33.22, 64.3254, None),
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
