"""US2897724A/example-1: camera lens, 8 elements, 100 mm, f/0.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 0.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (172, 14.93, (1.72275, 37.8)),  # 1
    (763.9, 0.77, None),
    (75.81, 28.56, (1.69116, 54)),
    (2029, 4.95, (1.59551, 39)),
    (46.06, 17.55, None),  # 5
    (0.0, 17.0, None),  # 6: stop
    (-44.59, 4.95, (1.68375, 31.3)),
    (174.7, 31.78, (1.69689, 55.45)),
    (-67.79, 0.77, None),
    (261.4, 14.66, (1.69689, 55.45)),  # 10
    (-324.4, 0.77, None),
    (107.5, 19.19, (1.69689, 55.45)),
    (-154.1, 3.07, (1.7211, 28.9)),
    (-959.7, 61.84, None),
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
