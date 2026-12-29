"""US6842298B1/table-3: catadioptric microscope objective, 14 elements, 9.4112 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.0  # nm
STOP = 1
EPD = 0.47056

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 25.0, None),  # 1: stop
    (33.695296, 4.0, 1.558611),
    (-37.093413, 18.962478, None),
    (-8.620183, 2.0, 1.558611),
    (-10.369405, 0.5, None),  # 5
    (11.074443, 2.0, 1.558611),
    (21.480782, 3.99975, None),
    (78.490827, 5.0, 1.558611),
    (47.787034, 13.247601, None),
    (178.58276, 5.0, 1.558611),  # 10
    (72.427167, 71.003404, None),
    (-73.55544, 5.0, 1.558611),
    (-131.363604, -5.0, "mirror"),
    (-73.55544, -71.003404, None),
    (72.427167, -5.0, 1.558611),  # 15
    (178.58276, -13.247601, None),
    (47.787034, -5.0, 1.558611),
    (78.490827, 5.0, "mirror"),
    (47.787034, 13.247601, None),
    (178.58276, 5.0, 1.558611),  # 20
    (72.427167, 71.003404, None),
    (-73.55544, 5.0, 1.558611),
    (-131.363604, 4.999004, None),
    (-10.2578, 5.565984, 1.558611),
    (-10.504881, 22.77639, None),  # 25
    (13.922164, 2.498855, 1.558611),
    (13.063636, 14.648618, None),
    (176.911005, 4.0, 1.558611),
    (-153.13093, 6.591557, None),
    (71.277073, 4.0, 1.558611),  # 30
    (150.529695, 58.60825, None),
    (158.344855, 7.324261, 1.558611),
    (-105.293511, 0.499719, None),
    (54.468603, 7.222634, 1.558611),
    (330.201607, 0.5, None),  # 35
    (26.746267, 7.815818, 1.558611),
    (46.758643, 0.5, None),
    (13.839957, 8.581743, 1.558611),
    (15.918572, 13.159604, None),
]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        if index == "mirror":
            sm.add_surface([radius, thickness, "REFL"])
        else:
            sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {}
out["bf"] = abs(float(lens.bfl))
print(json.dumps(out))
