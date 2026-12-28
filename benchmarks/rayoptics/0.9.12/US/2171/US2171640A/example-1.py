"""US2171640A/example-1: camera lens, 6 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1, 0.165, (1.5647, 55.8)),  # 1
    (-0.5807, 0.035, (1.6727, 32.2)),
    (-2.3148, 0.002, None),
    (0.3306, 0.172, (1.6259, 35.6)),
    (0.2245, 0.132, None),  # 5
    (0.0, 0.13, None),  # 6: stop
    (-0.3111, 0.052, (1.5955, 39.2)),
    (1.7212, 0.124, (1.6204, 60.3)),
    (-0.3876, 0.002, None),
    (2.6247, 0.083, (1.6204, 60.3)),  # 10
    (-0.8651, 0.5524, None),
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
