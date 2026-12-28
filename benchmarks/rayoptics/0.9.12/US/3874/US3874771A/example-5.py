"""US3874771A/example-5: camera lens, 7 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.88904, 0.101821, (1.717, 47.99)),  # 1
    (5.77321, 0.001177, None),
    (0.43607, 0.097113, (1.78831, 47.37)),
    (0.68124, 0.031782, None),
    (0.94172, 0.023739, (1.68893, 31.17)),  # 5
    (0.30648, 0.1427, None),
    (0.0, 0.142753, None),  # 7: stop
    (-0.34637, 0.022954, (1.7283, 28.68)),
    (7.48043, 0.102998, (1.78831, 47.37)),
    (-0.60714, 0.005689, None),  # 10
    (-1.74852, 0.087696, (1.78831, 47.37)),
    (-0.565, 0.00255, None),
    (3.29359, 0.056698, (1.744, 44.77)),
    (-2.61616, 0.70993, None),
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
