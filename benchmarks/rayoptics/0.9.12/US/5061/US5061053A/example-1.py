"""US5061053A/example-1: camera lens, 10 elements, 72 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 72 / 4.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (56.821, 2.5, (1.80518, 25.4)),  # 1
    (39.226, 2.04, None),
    (40.89, 9.35, (1.51633, 64.1)),
    (-194.297, 9.25, None),
    (-73.745, 1.5, (1.6968, 55.5)),  # 5
    (54.282, 2.3, None),
    (-60.886, 1.6, (1.6968, 55.5)),
    (30.057, 3.9, (1.80518, 25.4)),
    (409.381, 22.78, None),
    (0.0, 0.9, None),  # 10: stop
    (65.971, 4.46, (1.51633, 64.1)),
    (-65.971, 0.1, None),
    (43.333, 5.51, (1.51633, 64.1)),
    (-43.333, 1.7, (1.80518, 25.4)),
    (-439.612, 33.71, None),  # 15
    (80.409, 4.54, (1.58267, 46.4)),
    (-195.051, 11.78, None),
    (-26.679, 1.7, (1.58913, 61.2)),
    (-80.821, 39.8434, None),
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
