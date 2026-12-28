"""US2827835A/example-1: camera lens, 6 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (137.2, 15.6, (1.5256, 54.6)),  # 1
    (-66.71, 3.9, (1.72, 29.3)),
    (-161.1, 73.4, None),
    (0.0, 22.4, None),  # 4: stop
    (52.82, 13.2, (1.6968, 56.2)),  # 5
    (-491.1, 6.5, None),
    (259.9, 5.2, (1.72, 29.3)),
    (23.35, 13.0, (1.5725, 42.5)),
    (-158.7, 5.5, None),
    (-53.33, 1.3, (1.8037, 41.8)),  # 10
    (440, 8.6028, None),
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
