"""US3740120A/table-3: camera lens, 8 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 9
EPD = 1 / 2.8

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (1.1168, 0.0938, 1.48914),  # 1
    (0.6502, 0.232, None),
    (2.5134, 0.1063, 1.67133),
    (-5.1781, 0.0036, None),
    (2.6916, 0.0659, 1.48914),  # 5
    (0.4386, 0.333, None),
    (0.8065, 0.2499, 1.67341),
    (1.3128, 0.07475, None),
    (0.0, 0.03265, None),  # 9: stop
    (2.1461, 0.1343, 1.69401),  # 10
    (-1.6137, 0.1053, None),
    (-1.1436, 0.0394, 1.7918),
    (1.6062, 0.0573, None),
    (-1.4697, 0.0788, 1.69401),
    (-0.7285, 0.0036, None),  # 15
    (4.1926, 0.1071, 1.69401),
    (-0.9818, 1.373, None),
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
