"""US4443070A/embodiment-1: camera lens, 7 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (88.811, 8.73, (1.7725, 49.62)),  # 1
    (468.027, 0.21, None),
    (48.472, 9.23, (1.744, 44.87)),
    (77.06, 4.91, None),
    (104.392, 3.03, (1.68893, 31.16)),  # 5
    (32.532, 15.0, None),
    (0.0, 14.77, None),  # 7: stop
    (-32.861, 2.04, (1.7552, 27.53)),
    (277.302, 12.84, (1.8061, 40.74)),
    (-56.417, 0.21, None),  # 10
    (-152.163, 8.24, (1.8042, 46.5)),
    (-58.55, 0.19, None),
    (290.78, 6.21, (1.72, 50.34)),
    (-210.359, 73.78, None),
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
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
