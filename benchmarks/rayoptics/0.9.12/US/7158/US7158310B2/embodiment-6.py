"""US7158310B2/embodiment-6: microscope objective, 13 elements, 4.5 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.1

ROWS = [  # radius (0 is flat), thickness, index
    (6.2338, 2.15, 1.738),  # 1
    (8.909, 2.5333, None),
    (0.0, 1.0, 1.61336),
    (4.5365, 2.5, None),
    (-6.6201, 1.0, 1.48749),  # 5
    (7.6651, 3.2789, 1.497),
    (-13.1997, 0.2546, None),
    (265.4354, 2.5874, 1.43875),
    (-8.8689, 1.5, 1.61336),
    (-15.3649, 0.445, None),  # 10
    (53.324, 1.3013, 1.43875),
    (-43.4784, 0.3034, None),
    (11.3411, 4.9932, 1.43875),
    (-9.0817, 1.65, 1.61336),
    (0.0, 0.7549, None),  # 15
    (8.696, 4.9892, 1.43875),
    (-9.5704, 1.5, 1.61336),
    (-98.6582, 1.45, None),
    (14.6149, 1.7643, 1.43875),
    (-19.0258, 0.144, None),  # 20
    (3.0554, 3.3998, 1.755),
    (2.4258, 0.4, None),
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
print(json.dumps(out))
