"""US2124356A/example-1: camera lens, 7 elements, 100 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 1.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (67.2, 10.8, (1.6369, 56)),  # 1
    (309.2, 0.52, None),
    (38.36, 12.1, (1.6707, 47.4)),
    (107.22, 7.8, (1.4644, 66)),
    (-269.2, 2.0, (1.689, 30.9)),  # 5
    (23.68, 12.32, None),
    (0.0, 4.08, None),  # 7: stop
    (207, 22.7, (1.6574, 50.8)),
    (-23.4, 3.6, (1.54832, 53.3)),
    (57, 8.0, (1.6574, 50.8)),  # 10
    (-224.2, 41.193, None),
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
