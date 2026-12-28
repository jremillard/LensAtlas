"""US2959102A/example-1: camera lens, 7 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # the stop is behind it, no result depends on that
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.5842, 0.0795, (1.6935, 53.5)),  # 1
    (1.3333, 0.002, None),
    (0.4094, 0.106, (1.6935, 53.5)),
    (3.1211, 0.022, (1.6083, 39.58)),
    (0.2587, 0.2904, None),  # 5
    (-0.2351, 0.022, (1.7003, 30.28)),  # 6: stop
    (-0.7194, 0.0854, (1.6935, 53.5)),
    (-0.2901, 0.002, None),
    (-1.0341, 0.051, (1.6935, 53.5)),
    (-0.6757, 0.002, None),  # 10
    (4.223, 0.06, (1.6935, 53.5)),
    (-1.5925, 0.7017, None),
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
