"""US4426137A/example-1: camera lens, 6 elements, 100 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (65.58, 5.53, (1.7481, 52.06)),  # 1
    (165.4, 0.12, None),
    (37.47, 12.53, (1.67025, 57.58)),
    (463.86, 7.25, (1.62004, 36.35)),
    (23.59, 13.0, None),  # 5
    (0.0, 12.799, None),  # 6: stop
    (-28.6, 1.84, (1.75692, 31.7)),
    (479.12, 7.62, (1.744, 45.06)),
    (-38.98, 9.828, None),
    (229.12, 5.53, (1.79668, 45.52)),  # 10
    (-82.33, 49.174, None),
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
