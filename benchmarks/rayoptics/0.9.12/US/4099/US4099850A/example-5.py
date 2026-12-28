"""US4099850A/example-5: camera lens, 6 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (356.822, 10.49, (1.62374, 47)),  # 1
    (2169.231, 0.35, None),
    (199.301, 5.594, (1.62041, 60.3)),
    (55.245, 95.455, None),
    (84.965, 9.79, (1.70154, 41.1)),  # 5
    (-187.203, 2.797, None),
    (0.0, 16.783, None),  # 7: stop
    (-75.15, 15.734, (1.7552, 27.5)),
    (122.028, 3.846, None),
    (-314.685, 9.441, (1.62041, 60.3)),  # 10
    (-63.217, 0.35, None),
    (286.713, 8.741, (1.58913, 61.2)),
    (-174.126, 137.35, None),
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
