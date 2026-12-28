"""US2967459A/example-1: camera lens, 6 elements, 1 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.28417, 0.08596, (1.6935, 53.4)),  # 1
    (0.0, 0.02686, (1.62374, 47)),
    (0.20166, 0.02177, None),
    (0.40762, 0.05174, (1.54869, 45.4)),
    (0.81033, 0.0324, None),  # 5
    (0.0, 0.03999, None),  # 6: stop
    (-0.55519, 0.03506, (1.52944, 51.8)),
    (-0.26899, 0.01357, None),
    (-0.20426, 0.02375, (1.64769, 33.9)),
    (0.0, 0.12045, (1.717, 47.9)),  # 10
    (-0.28363, 0.8649, None),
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
