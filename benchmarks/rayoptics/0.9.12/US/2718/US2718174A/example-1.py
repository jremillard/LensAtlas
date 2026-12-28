"""US2718174A/example-1: camera lens, 8 elements, 0.95 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.95 / 1.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.8201, 0.12, (1.6713, 47)),  # 1
    (60.83, 0.004, None),
    (0.4244, 0.122, (1.6713, 47)),
    (1.3983, 0.083, (1.5414, 47.1)),
    (-2.1219, 0.026, (1.7572, 27.5)),  # 5
    (0.2829, 0.123, None),
    (0.0, 0.057, None),  # 7: stop
    (-0.6576, 0.018, (1.5414, 47.1)),
    (0.5712, 0.1931, (1.6738, 47)),
    (-0.2386, 0.0181, (1.648, 47.8)),  # 10
    (-0.77, 0.004, None),
    (1.241, 0.07, (1.6216, 60.2)),
    (-2.096, 0.4402, None),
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
