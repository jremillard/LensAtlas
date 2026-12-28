"""US7656591B2/example-1: camera lens, 9 elements, 41.2 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 41.2 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (49.752, 3.0, (1.83481, 42.72)),  # 1
    (32.115, 5.7, None),
    (130, 4.1, (1.75692, 31.59)),
    (-492.062, 1.0, None),
    (138.964, 2.4, (1.49782, 82.56)),  # 5
    (19.308, 16.0, None),
    (42.141, 4.6, (1.788, 47.38)),
    (-310.529, 2.4, (1.56732, 42.72)),
    (73.8, 6.5, None),
    (80.318, 6.0, (1.618, 63.38)),  # 10
    (-37.349, 1.0, None),
    (0.0, 4.5, None),  # 12: stop
    (-28.492, 9.2, (1.71736, 29.52)),
    (70.877, 1.9, None),
    (-95.52, 3.2, (1.48749, 70.45)),  # 15
    (-25.721, 0.1, None),
    (270.998, 3.4, (1.804, 46.58)),
    (-59.752, 56.4995, None),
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
