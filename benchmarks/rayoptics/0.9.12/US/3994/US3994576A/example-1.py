"""US3994576A/example-1: camera lens, 5 elements, 1 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 2.9

ROWS = [  # radius (0 is flat), thickness, index
    (0.39, 0.09, 1.681),  # 1
    (0.91453, 0.0014, None),
    (0.3515, 0.07, 1.72),
    (0.70339, 0.02844, None),
    (2.35386, 0.02055, 1.785),  # 5
    (0.25217, 0.05339, None),
    (0.0, 0.04824, None),  # 7: stop
    (2.50017, 0.028999, 1.638),
    (0.32, 0.115965, 1.744),
    (-1.135, 0.6341, None),  # 10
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
