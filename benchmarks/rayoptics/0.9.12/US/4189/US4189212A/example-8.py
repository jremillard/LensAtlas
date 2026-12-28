"""US4189212A/example-8: zoom lens, 11 elements, 25.5 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 25.5 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (80, 3.5, (1.77279, 49.4)),  # 1
    (32.471, 10.0, None),
    (-630, 5.0, (1.60342, 38)),
    (-70.3, 0.1, None),
    (-217.401, 3.3, (1.80279, 46.8)),  # 5
    (38.907, 18.9, None),
    (57.924, 3.6, (1.80518, 25.5)),
    (106.702, 35.412, None),
    (56.8, 2.9, (1.53172, 48.9)),
    (-86.7, 1.2, (1.80518, 25.5)),  # 10
    (-219.5, 0.1, None),
    (31.648, 4.0, (1.50137, 56.5)),
    (201, 0.1, None),
    (21.636, 6.8, (1.50137, 56.5)),
    (72.7, 1.0, None),  # 15
    (0.0, 2.8, None),  # 16: stop
    (-2100, 2.4, (1.79504, 28.4)),
    (16.739, 1.9, None),
    (185, 3.8, (1.4645, 65.8)),
    (-57.432, 0.1, None),  # 20
    (174.5, 2.3, (1.50137, 56.5)),
    (-58.829, 39.612, None),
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
