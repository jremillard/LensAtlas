"""Lithography lens with a concave mirror, 193 nm, NA 0.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 24  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 23.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (783.166, 16.0, 1.560294),  # 1
    (-515.921, 37.0, None),
    (352.768, 18.6, 1.560294),
    (-777.475, 58.5, None),
    (121.651, 18.0, 1.560294),  # 5
    (251.178, 8.8, None),
    (409.772, 8.2, 1.560294),
    (163.421, 9.0, None),
    (211.582, 8.038, 1.560294),
    (111.743, 204.7, None),  # 10
    (784.023, 9.5, 1.560294),
    (459.714, 22.8, None),
    (-187.597, 9.0, 1.560294),
    (-289.859, 0.5, None),
    (412.963, 15.1, 1.560294),  # 15
    (734.6, 9.3, None),
    (0.0, 15.5, 1.560294),
    (-440.338, 5.0, None),
    (0.0, 75.0, 1.560294),
    (0.0, -75.0, "mirror"),  # 20
    (0.0, -2.0, None),
    (0.0, -6.0, 1.560294),
    (0.0, -10.013, None),
    (306.965, 10.013, "mirror"),
    (0.0, 6.0, 1.560294),  # 25
    (0.0, 2.0, None),
    (0.0, 150.0, 1.560294),
    (0.0, 2.0, None),
    (0.0, 6.0, 1.560294),
    (0.0, 2.0, None),  # 30
    (105.5, 11.95, 1.560294),
    (417.322, 5.2, None),
    (-295.611, 7.2, 1.560294),
    (0.0, 2.242, None),
    (353.817, 17.033, 1.560294),  # 35
    (-791.855, 1.2, None),
    (417.369, 18.0, 1.560294),
    (-787.124, 2.1, None),
    (252.726, 12.4, 1.5010724),
    (702.015, 6.205, None),  # 40
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
