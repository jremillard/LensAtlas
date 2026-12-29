"""US7646533B2/table-11: catadioptric microscope objective, 12 elements, 5.0577 mm, NA 0.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 266.0  # nm
STOP = 11
EPD = 9.812

ROWS = [  # radius (0 is flat), thickness, index
    (27.479, 1.563, 1.499683),  # 1
    (9.002, 2.5, None),
    (36.861, 2.5, 1.499683),
    (-75.288, 0.125, None),
    (25.832, 2.813, 1.499683),  # 5
    (1469.98, 0.125, None),
    (7.763, 1.874, 1.499683),
    (6.48, 5.516, None),
    (-10.611, 2.801, 1.499683),
    (-9.389, 0.448, None),  # 10
    (0.0, 0.417, None),  # 11: stop
    (139.617, 9.574, 1.499683),
    (-17.917, 0.625, None),
    (-22.937, 2.5, 1.499683),
    (-13.655, 0.125, None),  # 15
    (-26.113, 2.5, 1.499683),
    (-13.608, 0.125, None),
    (9.138, 3.125, 1.499683),
    (-173.251, 2.499, None),
    (0.0, 11.598, None),  # 20
    (-166.466, 2.813, 1.499683),
    (-172.097, 1.316, None),
    (112.593, 4.359, 1.499683),
    (0.0, -4.359, "mirror"),
    (112.593, -1.316, None),  # 25
    (-172.097, -2.813, 1.499683),
    (-166.466, -11.598, None),
    (23.807, 11.598, "mirror"),
    (-166.466, 2.813, 1.499683),
    (-172.097, 1.316, None),  # 30
    (112.593, 4.359, 1.499683),
    (0.0, 0.375, None),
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
