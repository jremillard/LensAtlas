"""US7646533B2/table-4: catadioptric microscope objective, 9 elements, 4.6536 mm, NA 0.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 266.0  # nm
STOP = 1
EPD = 9.0281

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 5.623, None),  # 1: stop
    (-246.131, 3.5, 1.499683),
    (-7.989, 0.1, None),
    (27.207, 2.0, 1.499683),
    (-30.185, 2.38, None),  # 5
    (-8.354, 5.185, 1.499683),
    (-9.929, 10.991, None),
    (-40.672, 25.0, 1.499683),
    (-34.03, 7.923, None),
    (-1215.7, -7.923, "mirror"),  # 10
    (-34.03, -25.0, 1.499683),
    (-40.672, -10.991, None),
    (44.837, 10.991, "mirror"),
    (-40.672, 25.0, 1.499683),
    (-34.03, 7.923, None),  # 15
    (0.0, 0.8, None),
    (8.049, 2.0, 1.499683),
    (-11.644, 1.2, None),
    (0.0, 14.717, None),
    (-818.577, 3.658, 1.499683),  # 20
    (-698.747, -3.658, "mirror"),
    (-818.577, -14.717, None),
    (23.366, 14.717, "mirror"),
    (-818.577, 3.658, 1.499683),
    (-698.747, 0.3, None),  # 25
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
