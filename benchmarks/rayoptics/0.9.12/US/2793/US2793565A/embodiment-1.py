"""US2793565A/embodiment-1: camera lens, 6 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (113.42, 6.74, (1.6224, 60.3)),  # 1
    (64.09, 72.83, None),
    (75.83, 8.09, (1.6051, 42.2)),
    (0.0, 5.39, None),
    (30.48, 9.71, (1.6583, 51)),  # 5
    (167.09, 3.24, (1.6645, 35.9)),
    (21.91, 7.55, None),
    (0.0, 8.09, None),  # 8: stop
    (-25.4, 3.24, (1.7588, 26.7)),
    (-37.41, 0.27, None),  # 10
    (-237.54, 9.31, (1.6224, 60.3)),
    (-36.14, 98.7402, None),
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
