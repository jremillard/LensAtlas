"""US4588264A/embodiment-1: microscope objective, 11 elements, 1 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius (0 is flat), thickness, index
    (3.3732, 0.4297, 1.74127),  # 1
    (-3.3732, 0.7161, 1.74868),
    (1.2321, 2.7785, None),
    (-3.7356, 0.3724, 1.71763),
    (19.194, 1.7616, 1.49805),  # 5
    (-2.3409, 0.0086, None),
    (18.1066, 0.2864, 1.61705),
    (3.4367, 1.7187, 1.43388),
    (-2.9229, 0.2864, 1.75031),
    (-6.5873, 0.0286, None),  # 10
    (4.8696, 1.8619, 1.43388),
    (-3.3514, 0.5442, 1.75716),
    (-6.0714, 0.0086, None),
    (3.7418, 0.7877, 1.49805),
    (32.1403, 0.0086, None),  # 15
    (1.8908, 0.802, 1.62254),
    (3.2947, 1.7736, None),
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
