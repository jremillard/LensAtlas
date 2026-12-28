"""US2441093A/example-2: camera lens, 5 elements, 100 mm, f/6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 6.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (29.8, 3.39, (1.572, 57.4)),  # 1
    (-34.8, 0.98, (1.617, 38.5)),
    (61.3, 8.76, None),
    (17.7, 1.67, (1.62, 60.3)),
    (23.6, 6.75, None),  # 5
    (0.0, 20.0, None),  # 6: stop
    (-11.2, 0.98, (1.755, 47.2)),
    (-64.9, 0.05, None),
    (190.9, 2.46, (1.575, 41.4)),
    (-17.6, 38.28, None),  # 10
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
