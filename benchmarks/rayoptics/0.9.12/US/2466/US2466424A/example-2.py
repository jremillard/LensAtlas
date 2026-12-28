"""US2466424A/example-2: camera lens, 7 elements, 100 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.7, 5.8, (1.62, 60.4)),  # 1
    (118.4, 2.7, None),
    (36, 6.1, (1.697, 56.1)),
    (189, 5.0, (1.575, 41.4)),
    (24.2, 6.7, None),  # 5
    (0.0, 5.0, None),  # 6: stop
    (-30.2, 4.2, (1.575, 41.4)),
    (297.8, 6.2, (1.62, 60.4)),
    (-40.7, 0.6, None),
    (0.0, 5.5, (1.744, 45.8)),  # 10
    (-36.6, 2.1, (1.617, 38.5)),
    (-118.4, 74.6, None),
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
