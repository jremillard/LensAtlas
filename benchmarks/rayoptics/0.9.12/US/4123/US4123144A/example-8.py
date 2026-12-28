"""US4123144A/example-8: camera lens, 6 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 6
EPD = 100 / 2

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (82.13, 7.67, 1.7343),  # 1
    (375.73, 0.38, None),
    (39.43, 13.8, 1.67133),
    (0.0, 2.49, 1.7919),
    (28.74, 12.08, None),  # 5
    (0.0, 12.84, None),  # 6: stop
    (-28.74, 1.92, 1.65222),
    (0.0, 10.03, 1.79227),
    (-39.43, 0.38, None),
    (0.0, 7.09, 1.79227),  # 10
    (-82.13, 71.77, None),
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
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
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
