"""US2818776A/example-1: camera lens, 5 elements, 100 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.8, 6.33, (1.67, 47.2)),  # 1
    (136.38, 1.0, None),
    (41.76, 11.14, (1.657, 50.9)),
    (-226, 3.16, (1.668, 32.3)),
    (24.95, 9.3, None),  # 5
    (0.0, 7.52, None),  # 6: stop
    (-25.27, 9.26, (1.649, 33.8)),
    (-35.89, 0.08, None),
    (985.84, 8.11, (1.62, 60.3)),
    (-52.05, 70.0098, None),  # 10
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
