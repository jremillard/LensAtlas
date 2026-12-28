"""US7982961B2/table-3: microscope objective, 12 elements, 9 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (11.0024, 2.7963, 1.74),  # 1
    (15.7407, 1.5001, 1.48749),
    (8.0524, 6.0834, None),
    (-10.9067, 2.6575, 1.6134),
    (-80.3661, 4.8881, 1.497),  # 5
    (-26.1348, 0.5, None),
    (133.8761, 6.3553, 1.43875),
    (-10.937, 1.5, 1.63775),
    (-21.3045, 1.0, None),
    (21.5593, 5.4413, 1.43875),  # 10
    (-26.1015, 1.5, 1.63775),
    (15.6541, 6.489, 1.497),
    (-30.2237, 0.3, None),
    (16.1325, 3.1199, 1.497),
    (77.3158, 0.3, None),  # 15
    (9.2588, 3.6699, 1.56907),
    (15.9503, 0.2, None),
    (11.1623, 7.4753, 1.883),
    (6.1356, 1.4134, None),
    (0.0, 0.17, 1.521),  # 20
]


def build(rows, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
out["bf"] = float(lens.bfl)
print(json.dumps(out))
