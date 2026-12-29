"""US2845845A/example-1: camera lens, 8 elements, 100 mm, f/5.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 5.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (41.22, 4.04, (1.657, 57)),  # 1
    (27.44, 37.02, None),
    (58.11, 2.69, (1.717, 48)),
    (18.03, 12.91, (1.691, 54)),
    (-26.37, 3.23, (1.62427, 46.8)),  # 5
    (145.29, 0.96, None),
    (0.0, 0.94, None),  # 7: stop
    (-140.37, 3.12, (1.62411, 57)),
    (25.47, 12.48, (1.691, 54)),
    (-17.42, 2.6, (1.717, 48)),  # 10
    (-56.15, 35.77, None),
    (-26.51, 4.42, (1.6531, 33.5)),
    (-39.82, 58.76, None),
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
