"""US2350035A/example-1: camera lens, 7 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (88.9, 12.5, (1.698, 56.1)),  # 1
    (458, 0.8, None),
    (39.1, 14.7, (1.639, 55.5)),
    (97, 2.9, (1.621, 36.2)),
    (26.9, 12.9, None),  # 5
    (0.0, 8.0, None),  # 6: stop
    (-40.7, 7.0, (1.689, 30.9)),
    (-382.8, 18.4, (1.698, 56.1)),
    (-51.5, 0.4, None),
    (98.5, 14.9, (1.744, 45.8)),  # 10
    (-74.3, 4.3, (1.649, 33.8)),
    (0.0, 55.3792, None),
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
