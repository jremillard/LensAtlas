"""US2730017A/example-1: camera lens, 6 elements, 100 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 4.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.288, 5.183, (1.58987, 61.2)),  # 1
    (-47.056, 1.382, (1.72381, 38)),
    (240.306, 0.494, None),
    (177.947, 1.185, (1.72381, 38)),
    (75.934, 14.82, None),  # 5
    (0.0, 10.999, None),  # 6: stop
    (92.523, 2.814, (1.62355, 47)),
    (-116.367, 4.305, None),
    (-17.229, 1.728, (1.58192, 40.8)),
    (40.117, 2.962, (1.75512, 27.5)),  # 10
    (-199.48, 37.203, None),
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
