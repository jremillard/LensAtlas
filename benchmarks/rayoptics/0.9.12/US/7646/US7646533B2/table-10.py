"""US7646533B2/table-10: catadioptric microscope objective, 12 elements, 4.0008 mm, NA 0.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 213.0  # nm
STOP = 1  # not given here
EPD = 7.7616

ROWS = [  # radius (0 is flat), thickness, index
    (22.471, 1.25, 1.53518),  # 1
    (7.395, 2.0, None),
    (39.732, 2.0, 1.53518),
    (-52.562, 0.1, None),
    (17.947, 2.25, 1.53518),  # 5
    (8869.5, 0.1, None),
    (6.686, 1.5, 1.53518),
    (5.427, 4.362, None),
    (-9.58, 2.001, 1.53518),
    (-7.651, 4.474, None),  # 10
    (-23.309, 2.0, 1.53518),
    (-10.088, 0.566, None),
    (-18.544, 2.0, 1.53518),
    (-10.746, 0.1, None),
    (-14.286, 2.0, 1.53518),  # 15
    (-9.423, 0.1, None),
    (7.162, 2.5, 1.53518),
    (261.022, 1.999, None),
    (0.0, 9.522, None),
    (-141.985, 2.253, 1.53518),  # 20
    (-141.433, 1.364, None),
    (106.906, 3.872, 1.53518),
    (0.0, -3.872, "mirror"),
    (106.906, -1.364, None),
    (-141.433, -2.253, 1.53518),  # 25
    (-141.985, -9.522, None),
    (19.985, 9.522, "mirror"),
    (-141.985, 2.253, 1.53518),
    (-141.433, 1.364, None),
    (106.906, 3.872, 1.53518),  # 30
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
