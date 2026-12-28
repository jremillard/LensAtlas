"""US7646533B2/table-9: catadioptric microscope objective, 12 elements, 12.002 mm, NA 0.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 266.0  # nm
STOP = 1  # not given here
EPD = 23.284

ROWS = [  # radius (0 is flat), thickness, index
    (122.274, 3.75, 1.499683),  # 1
    (21.831, 6.0, None),
    (201.419, 6.0, 1.499683),
    (-95.809, 0.3, None),
    (57.148, 6.75, 1.499683),  # 5
    (-459.787, 0.3, None),
    (27.916, 4.0, 1.499683),
    (22.298, 11.408, None),
    (-21.925, 5.0, 1.499683),
    (-21.671, 17.531, None),  # 10
    (-63.955, 6.0, 1.499683),
    (-31.122, 0.1, None),
    (0.0, 0.0, None),
    (150.035, 6.0, 1.499683),
    (-53.788, 2.965, None),  # 15
    (-29.055, 5.0, 1.499683),
    (-26.898, 9.384, None),
    (24.585, 6.0, 1.499683),
    (-80.461, 5.999, None),
    (0.0, 30.59, None),  # 20
    (-424.22, 6.0, 1.499683),
    (-401.074, 4.086, None),
    (325.485, 14.718, 1.499683),
    (0.0, -14.718, "mirror"),
    (325.485, -4.086, None),  # 25
    (-401.074, -6.0, 1.499683),
    (-424.22, -30.59, None),
    (64.605, 30.59, "mirror"),
    (-424.22, 6.0, 1.499683),
    (-401.074, 4.086, None),  # 30
    (325.485, 14.718, 1.499683),
    (0.0, 0.3, None),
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
