"""US2771817A/example-1: camera lens, 7 elements, 100 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50.3, 4.57, (1.7551, 47.2)),  # 1
    (85.63, 0.87, None),
    (38.47, 6.36, (1.734, 51)),
    (289.2, 3.48, (1.617, 36.6)),
    (26.79, 8.3, None),  # 5
    (0.0, 8.0, None),  # 6: stop
    (-28.8, 1.98, (1.689, 30.9)),
    (365.9, 6.01, (1.7767, 44.7)),
    (-36, 4.11, None),
    (-282.9, 3.5, (1.8804, 41.1)),  # 10
    (-68.09, 1.1, None),
    (-47.89, 2.33, (1.8037, 41.8)),
    (-60.87, 73.0026, None),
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
