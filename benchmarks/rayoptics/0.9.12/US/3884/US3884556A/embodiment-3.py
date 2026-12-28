"""US3884556A/embodiment-3: camera lens, 7 elements, 1 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.6253, 0.1858, (1.72, 42.1)),  # 1
    (3.2365, 0.0046, None),
    (0.9343, 0.0697, (1.618, 63.4)),
    (0.4107, 0.1802, None),
    (1.025, 0.0697, (1.713, 54)),  # 5
    (0.4124, 0.1263, None),
    (1.1107, 0.6153, (1.5955, 39.2)),
    (-0.7086, 0.01057, None),
    (0.0, 0.06373, None),  # 9: stop
    (-1.1192, 0.2164, (1.8467, 23.9)),  # 10
    (3.8385, 0.0302, None),
    (-2.0152, 0.0929, (1.618, 63.4)),
    (-0.6649, 0.007, None),
    (-11.869, 0.1254, (1.618, 63.4)),
    (-0.9824, 1.7335, None),  # 15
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
