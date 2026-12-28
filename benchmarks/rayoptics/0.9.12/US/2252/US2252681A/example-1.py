"""US2252681A/example-1: camera lens, 7 elements, 100 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (60.2, 11.3, (1.573, 57.4)),  # 1
    (379.2, 1.9, None),
    (42, 13.9, (1.611, 57.2)),
    (214, 3.7, (1.605, 38.2)),
    (24.9, 7.8, None),  # 5
    (0.0, 10.0, None),  # 6: stop
    (-27.4, 3.7, (1.689, 30.9)),
    (-73.1, 7.9, (1.744, 45.8)),
    (-37.8, 1.9, None),
    (0.0, 3.8, (1.689, 30.9)),  # 10
    (60.8, 12.8, (1.744, 45.8)),
    (-68.3, 63.2696, None),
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
