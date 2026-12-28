"""US6038085A/embodiment-1: camera lens, 8 elements, 1 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 1.24

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.273, 0.593, (1.7725, 49.6)),  # 1
    (2.676, 1.036, None),
    (8.135, 0.663, (1.7725, 49.6)),
    (1.964, 2.698, None),
    (-9.704, 0.628, (1.8061, 40.9)),  # 5
    (6.696, 1.343, (1.84666, 23.8)),
    (-5.864, 0.872, None),
    (0.0, 1.374, None),  # 8: stop
    (10.535, 0.419, (1.84666, 23.8)),
    (2.619, 1.867, (1.54814, 45.8)),  # 10
    (-4.9, 0.052, None),
    (4.449, 0.419, (1.84666, 23.8)),
    (2.315, 1.985, (1.7725, 49.6)),
    (-7.807, 1.657, None),
    (0.0, 1.744, (1.5168, 64.2)),  # 15
    (0.0, -0.0002, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
print(json.dumps(out))
