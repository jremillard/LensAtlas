"""US12535649B2/objective-4: microscope objective, 14 elements, 3.6 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.76

ROWS = [  # radius (0 is flat), thickness, index
    (73.8152, 0.796, 1.80518),  # 1
    (-33.3089, 4.548, None),
    (39.7297, 0.941, 1.76182),
    (-10.8194, 1.0, 1.48749),
    (4.1357, 2.29, None),  # 5
    (-3.0222, 2.57, 1.65412),
    (-31.8644, 4.711, 1.56907),
    (-6.1484, 0.2, None),
    (241.4394, 4.506, 1.43875),
    (-6.0053, 1.0, 1.6134),  # 10
    (11.4067, 4.017, 1.43875),
    (-16.9791, 0.25, None),
    (12.395, 5.647, 1.43875),
    (-14.6608, 2.651, 1.673),
    (-49.6209, 2.208, None),  # 15
    (19.4171, 1.659, 1.6134),
    (8.0669, 5.361, 1.43875),
    (-37.1063, 0.15, None),
    (9.4401, 2.031, 1.56907),
    (30.7266, 0.2, None),  # 20
    (5.5048, 2.359, 1.883),
    (8.3496, 3.906, None),
    (0.0, 0.0, None),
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
out["fg1"] = float(build(ROWS[12:22]).fl_obj)
out["fg2"] = float(build(ROWS[0:12]).fl_obj)
print(json.dumps(out))
