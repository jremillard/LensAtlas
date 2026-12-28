"""US2646721A/example-1: camera lens, 7 elements, 1 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 1.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.66609, 0.03364, (1.70315, 41.1)),  # 1
    (0.41154, 0.1327, (1.62095, 60.3)),
    (1.96575, 0.01028, None),
    (0.41154, 0.1327, (1.62095, 60.3)),
    (1.96575, 0.01495, None),  # 5
    (2.45896, 0.04859, (1.5325, 46.2)),
    (0.24988, 0.1293, None),
    (0.0, 0.10432, None),  # 8: stop
    (-0.29417, 0.01962, (1.64783, 33.8)),
    (0.98213, 0.09812, (1.61948, 60.4)),  # 10
    (-0.41154, 0.00374, None),
    (2.45896, 0.06448, (1.70315, 41.1)),
    (-0.60869, 0.6002, None),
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
