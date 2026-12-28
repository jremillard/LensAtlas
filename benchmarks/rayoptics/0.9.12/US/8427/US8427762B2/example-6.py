"""US8427762B2/example-6: camera lens, 8 elements, 51.7 mm, f/1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 51.7 / 1.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (79.128, 2.61, (1.8, 29.8)),  # 1
    (140.443, 0.15, None),
    (50.901, 5.25, (1.59282, 68.6)),
    (672.458, 0.15, None),
    (27.169, 5.11, (1.59282, 68.6)),  # 5
    (39.794, 2.05, None),
    (107.583, 1.8, (1.58144, 40.8)),
    (19.565, 6.99, None),
    (0.0, 8.7, None),  # 9: stop
    (-19.019, 3.48, (1.84666, 23.8)),  # 10
    (-160.342, 5.98, (1.7725, 49.6)),
    (-29.577, 0.15, None),
    (-198.696, 4.98, (1.883, 40.8)),
    (-37.98, 0.15, None),
    (101.178, 3.38, (1.7725, 49.6)),  # 15
    (-439.751, 39.0, None),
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
