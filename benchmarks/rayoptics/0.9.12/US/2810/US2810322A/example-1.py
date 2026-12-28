"""US2810322A/example-1: camera lens, 4 elements, 1 mm, f/5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1 / 5.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.1889, 0.06634, (1.523, 59.6)),  # 1
    (-0.4733, 0.00203, None),
    (-0.468, 0.01156, (1.64769, 33.9)),
    (0.6255, 0.1421, None),
    (0.0, 0.07996, None),  # 5: stop
    (-0.1103, 0.01051, (1.523, 59.6)),
    (-0.2013, 0.02662, (1.6727, 32.2)),
    (-0.1686, 0.5085, None),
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
