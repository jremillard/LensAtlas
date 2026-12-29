"""US6801358B2/table-1: catadioptric microscope objective, 18 elements, 8.5293 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.304  # nm
STOP = 1
EPD = 0.42646

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -32.038, None),  # 1: stop
    (81.983, 5.0, 1.560287),
    (18.305, 4.216, None),
    (-27.049, 5.0, 1.560287),
    (-61.738, 33.261, None),  # 5
    (1276.054, 7.0, 1.560287),
    (-83.831, 0.5, None),
    (79.482, 8.0, 1.560287),
    (-229.25, 1.0, None),
    (47.191, 7.0, 1.560287),  # 10
    (138.08, 66.471, None),
    (14.544, 4.0, 1.560287),
    (514.189, 7.697, None),
    (0.0, 0.0, "mirror"),
    (0.0, -77.947, None),  # 15
    (50.786, -8.0, 1.560287),
    (139.802, -22.299, None),
    (32.934, -8.0, 1.560287),
    (60.774, 8.0, "mirror"),
    (32.934, 22.299, None),  # 20
    (139.802, 8.0, 1.560287),
    (50.786, 77.947, None),
    (0.0, 0.0, "mirror"),
    (0.0, -3.5, None),
    (0.0, -2.5, None),  # 25
    (-50.929, -5.724, 1.560287),
    (-41.159, -1.814, None),
    (302.166, -6.0, 1.560287),
    (24.557, -48.713, None),
    (544.674, -6.5, 1.560287),  # 30
    (89.379, -30.822, None),
    (-90.727, -12.569, 1.560287),
    (-64.505, -6.0, None),
    (-233.637, -8.0, 1.560287),
    (83.534, -0.5, None),  # 35
    (-92.578, -5.679, 1.560287),
    (1208.052, -0.5, None),
    (-50.386, -5.8316, 1.560287),
    (-146.956, -0.5, None),
    (-30.274, -5.971, 1.560287),  # 40
    (-56.351, -0.5, None),
    (-12.744, -7.155, 1.560287),
    (-12.195, -14.453, None),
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
