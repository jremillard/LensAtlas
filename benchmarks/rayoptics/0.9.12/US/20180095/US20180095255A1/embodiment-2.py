"""US20180095255A1/embodiment-2: camera lens, 7 elements, -115.76 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = -115.76 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (209.265, 1.35, (1.883, 40.76)),  # 1: stop
    (44.272, 5.67, (1.5927, 35.31)),
    (-71.835, 4.54, None),
    (-89.518, 1.45, (1.741, 52.64)),
    (41.92, 7.93, (1.6134, 44.27)),  # 5
    (-34.914, 1.8, (1.816, 46.62)),
    (140.73, 0.61, None),
    (55.318, 5.83, (1.72439, 32.05)),
    (-258.601, 1.6, (1.95906, 17.47)),
    (231.783, -120.5303, None),  # 10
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
