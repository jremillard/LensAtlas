"""US2641966A/example-1: camera lens, 6 elements, 100 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (72.98, 8.95, (1.622, 53.1)),  # 1
    (316.79, 0.2, None),
    (35.88, 12.75, (1.622, 53.1)),
    (0.0, 2.0, (1.596, 32.9)),
    (23.91, 10.0, None),  # 5
    (0.0, 10.0, None),  # 6: stop
    (-26.92, 2.0, (1.667, 33.1)),
    (-140.26, 12.15, (1.617, 54)),
    (-35.88, 0.2, None),
    (1040.58, 7.55, (1.613, 58.6)),  # 10
    (-57.43, 73.6919, None),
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
