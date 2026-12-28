"""US5640277A/embodiment-1: camera lens, 9 elements, 85 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 85 / 1.43

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.6447, 10.4, (1.603, 65.42)),  # 1
    (386.2789, 0.1, None),
    (41.3841, 8.1, (1.80411, 46.55)),
    (69.6421, 4.7, None),
    (108.1534, 2.4, (1.71736, 29.46)),  # 5
    (28.1317, 17.7999, None),
    (46.3814, 4.4, (1.80454, 39.61)),
    (238.4203, 2.4, None),
    (-84.9337, 2.2, (1.64831, 33.75)),
    (44.2102, 4.0, None),  # 10
    (0.0, 3.4, None),  # 11: stop
    (-53.7011, 2.0, (1.6727, 32.17)),
    (65.2634, 9.5, (1.86994, 39.82)),
    (-57.8447, 0.1, None),
    (93.4589, 3.5, (1.78797, 47.47)),  # 15
    (-213.8583, 1.2001, None),
    (-326.6053, 2.0, (1.7481, 52.3)),
    (-245.1387, 38.12, None),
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
