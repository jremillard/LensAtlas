"""US2170428A/example-1: camera lens, 4 elements, 100 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 100 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (85.4, 7.7, (1.6138, 56.3)),  # 1
    (-500, 0.5, None),
    (44.5, 19.0, (1.6138, 56.3)),
    (70, 4.5, None),
    (-135, 2.0, (1.7174, 29.5)),  # 5: stop
    (34.3, 19.0, None),
    (146, 8.0, (1.6138, 56.3)),
    (-46.8, 63.2102, None),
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
