"""US4013349A/example-1: camera lens, 10 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 100 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (121.1, 6.25, (1.49782, 67)),  # 1
    (35.73, 17.4, None),
    (45.74, 16.5, (1.66892, 45)),
    (-75.3, 4.4, (1.68064, 37.2)),
    (32, 1.94, None),  # 5
    (37, 16.3, (1.6583, 57.3)),
    (-41.3, 3.13, (1.51454, 64.3)),
    (0.0, 2.0, None),
    (0.0, 2.65, None),  # 9: stop
    (-131.7, 5.0, (1.58913, 61.3)),  # 10
    (30.3, 19.45, (1.65113, 55)),
    (-34.88, 1.69, None),
    (-30.13, 6.9, (1.65317, 39.6)),
    (81.6, 12.86, (1.691, 54.7)),
    (-45.44, 16.31, None),  # 15
    (-33.97, 2.8, (1.6405, 58)),
    (-82, 57.348, None),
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
