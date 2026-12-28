"""US2897723A/table-1: camera lens, 6 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.66834, 0.01, (1.74796, 44.9)),  # 1
    (1.5399, 0.001, None),
    (0.39242, 0.16, (1.69368, 55.1)),
    (-3.5481, 0.0237, (1.65533, 38.6)),
    (0.2476, 0.132, None),  # 5
    (0.0, 0.13, None),  # 6: stop
    (-0.33982, 0.02, (1.76167, 27.8)),
    (1, 0.118, (1.70594, 41.2)),
    (-0.45973, 0.009, None),
    (1.5399, 0.22, (1.74796, 44.9)),  # 10
    (-0.81752, 0.6176, None),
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
