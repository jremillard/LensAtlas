"""Lithography lens with mirrors, 248 nm, NA 0.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 17.9079  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (154.729, 17.442, 1.50839),  # 1
    (147.836, 17.86, None),
    (642.694, 17.442, 1.50839),
    (-939.006, 240.837, None),
    (-236.132, 20.93, 1.50839),  # 5
    (-343.127, 85.549, None),
    (694.2, 25.116, 1.50839),
    (-370.976, 175.727, None),
    (0.0, 120.558, 1.50839),
    (0.0, 2.016, None),  # 10
    (540.41, 13.953, 1.50839),
    (-299.296, 4.842, None),
    (-184.842, 7.757, 1.50839),
    (2217.512, 8.155, None),
    (-305.041, -8.155, "mirror"),  # 15
    (2217.512, -7.757, 1.50839),
    (-184.842, -4.842, None),
    (-299.296, -13.953, 1.50839),
    (540.41, -2.016, None),
    (0.0, -55.814, 1.50839),  # 20
    (0.0, 61.395, "mirror"),
    (0.0, 1.101, None),
    (90.557, 11.163, 1.50839),
    (184.45, 2.016, None),
    (75.556, 11.163, 1.50839),  # 25
    (64.512, 5.262, None),
    (113.909, 32.289, 1.50839),
    (813.059, 1.116, None),
    (211.059, 6.455, 1.50839),
    (0.0, 5.581, None),  # 30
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
