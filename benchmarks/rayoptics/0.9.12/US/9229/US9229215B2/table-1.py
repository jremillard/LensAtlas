"""US9229215B2/table-1: eyepiece, 11 elements, 10 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 10 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-86.74, 0.9, (1.51742, 52.212)),  # 1: stop
    (31.95, 0.23, None),
    (15.52, 8.2, (1.8042, 46.486)),
    (0.0, 1.6, (1.7495, 35.237)),
    (10.27, 3.17, None),  # 5
    (53.87, 3.1, (1.80518, 25.432)),
    (-19.63, 0.9, (1.497, 81.609)),
    (0.0, 5.48, None),
    (-10.5, 4.57, (1.7725, 49.615)),
    (-12.42, 8.64, None),  # 10
    (-47.94, 1.15, (1.80518, 25.432)),
    (19.86, 10.73, (1.6516, 58.597)),
    (-19.86, 0.23, None),
    (23.28, 5.25, (1.8042, 46.486)),
    (-164.35, 0.23, None),  # 15
    (13.88, 4.55, (1.7725, 49.615)),
    (137, 0.91, (1.76182, 26.517)),
    (16.24, 7.7977, None),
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
