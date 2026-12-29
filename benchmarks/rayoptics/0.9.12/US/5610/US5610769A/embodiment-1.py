"""US5610769A/embodiment-1: telephoto lens, 10 elements, 588 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17  # the stop is 30 behind it, no result depends on that
EPD = 588 / 4.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (199.668, 19.8, (1.49782, 82.5)),  # 1
    (-903.941, 4.2, None),
    (211.663, 18.7, (1.49782, 82.5)),
    (-554.241, 3.0, None),
    (-496.574, 7.7, (1.79631, 40.9)),  # 5
    (434.77, 45.5, None),
    (165.33, 5.5, (1.713, 53.9)),
    (78.881, 17.2, (1.59319, 67.9)),
    (360.129, 68.84, None),
    (8715.646, 4.3, (1.77279, 49.5)),  # 10
    (80.539, 8.4, None),
    (-95.423, 7.0, (1.80518, 25.4)),
    (-47.614, 4.0, (1.7481, 52.3)),
    (-162.956, 20.09, None),
    (959.581, 7.5, (1.49782, 82.5)),  # 15
    (-73.323, 5.0, (1.80458, 25.5)),
    (-94.745, 207.25, None),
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
