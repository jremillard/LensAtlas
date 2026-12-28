"""US2601593A/example-1: camera lens, 6 elements, 1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.2273, 0.06, (1.7, 41.2)),  # 1
    (0.3846, 0.04, (1.7, 30.3)),
    (0.1695, 0.025, None),
    (0.2801, 0.03, (1.61, 57.3)),
    (0.505, 0.026, None),  # 5
    (0.0, 0.026, None),  # 6: stop
    (-0.7692, 0.045, (1.61, 57.3)),
    (-0.3663, 0.027, None),
    (-0.1961, 0.035, (1.7, 30.3)),
    (-0.4762, 0.055, (1.7, 41.2)),  # 10
    (-0.2346, 0.8146, None),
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
