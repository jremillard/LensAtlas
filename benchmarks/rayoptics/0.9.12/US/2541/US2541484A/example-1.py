"""US2541484A/example-1: camera lens, 6 elements, 100 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 1.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (170.91, 19.36, (1.517, 64.5)),  # 1
    (-76.88, 6.34, (1.649, 33.8)),
    (1608, 0.97, None),
    (79.53, 11.62, (1.744, 45.8)),
    (144.64, 53.98, None),  # 5
    (0.0, 20.37, None),  # 6: stop
    (42.3, 16.54, (1.697, 56.2)),
    (-77.49, 4.13, (1.673, 32.2)),
    (121.34, 18.22, None),
    (-38.45, 2.07, (1.617, 36.6)),  # 10
    (-966.2, 10.0, None),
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
