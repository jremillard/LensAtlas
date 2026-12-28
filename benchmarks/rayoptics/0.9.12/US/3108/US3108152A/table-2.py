"""US3108152A/table-2: telephoto lens, 5 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 8
EPD = 1 / 2.8

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (0.62637, 0.05, 1.62303),  # 1
    (1.0841, 0.0006, None),
    (0.45154, 0.042, 1.62303),
    (0.67283, 0.0006, None),
    (0.30417, 0.07378, 1.55897),  # 5
    (0.0, 0.1312, 1.67764),
    (0.19572, 0.04248, None),
    (0.0, 0.12452, None),  # 8: stop
    (0.51413, 0.028, 1.69416),
    (1.41901, 0.4812, None),  # 10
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
