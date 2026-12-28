"""US1786916A/example-1: camera lens, 7 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (86.19, 11.1, (1.64238, 48)),  # 1
    (331.04, 1.7, None),
    (46.35, 16.07, (1.62377, 53)),
    (-1118.78, 2.22, (1.56926, 42.5)),
    (29.19, 10.0, None),  # 5
    (0.0, 9.58, None),  # 6: stop
    (-39.81, 5.23, (1.64579, 34)),
    (52.1, 22.2, (1.64238, 48)),
    (-55, 11.74, None),
    (109.69, 11.62, (1.64238, 48)),  # 10
    (-68.2, 2.74, (1.67292, 32.2)),
    (-124.13, 68.2878, None),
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
