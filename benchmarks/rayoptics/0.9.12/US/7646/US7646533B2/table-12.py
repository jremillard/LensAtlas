"""US7646533B2/table-12: catadioptric microscope objective, 12 elements, 7.9999 mm, NA 0.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 266.0  # nm
STOP = 13
EPD = 15.52

ROWS = [  # radius (0 is flat), thickness, index
    (95.881, 3.0, 1.499683),  # 1
    (-222.514, 0.25, None),
    (35.188, 1.5, 1.499683),
    (13.819, 3.0, None),
    (38.675, 3.0, 1.499683),  # 5
    (514.805, 4.321, None),
    (20.381, 3.0, 1.499683),
    (46.874, 0.25, None),
    (9.745, 2.5, 1.499683),
    (7.867, 6.168, None),  # 10
    (8.053, 2.5, 1.499683),
    (7.732, 3.863, None),
    (0.0, 1.28, None),  # 13: stop
    (-578.786, 3.0, 1.499683),
    (-14.4, 0.25, None),  # 15
    (51.78, 11.257, 1.499683),
    (-14.562, 0.25, None),
    (10.115, 2.0, 1.499683),
    (-26.769, 3.0, None),
    (0.0, 8.25, None),  # 20
    (-123.061, 2.5, 1.499683),
    (-137.847, 1.065, None),
    (71.249, 3.447, 1.499683),
    (0.0, -3.447, "mirror"),
    (71.249, -1.065, None),  # 25
    (-137.847, -2.5, 1.499683),
    (-123.061, -8.25, None),
    (18.535, 8.25, "mirror"),
    (-123.061, 2.5, 1.499683),
    (-137.847, 1.065, None),  # 30
    (71.249, 3.447, 1.499683),
    (0.0, 0.35, None),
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
