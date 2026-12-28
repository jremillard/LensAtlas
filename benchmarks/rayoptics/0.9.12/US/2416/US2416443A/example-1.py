"""US2416443A/example-1: camera lens, 5 elements, 100 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (43.36, 7.45, (1.506, 57)),  # 1
    (815, 0.0, None),
    (33.16, 13.57, (1.506, 57)),
    (-125.5, 1.69, (1.591, 31)),
    (39.76, 3.75, None),  # 5
    (-183.4, 1.69, (1.591, 31)),
    (28.41, 6.5, None),  # 7: stop
    (74.52, 6.4, (1.591, 31)),
    (-67.57, 59.61, None),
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
