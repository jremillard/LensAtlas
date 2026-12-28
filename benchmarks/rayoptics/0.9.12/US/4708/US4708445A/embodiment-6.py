"""US4708445A/embodiment-6: camera lens, 9 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.206, 0.0278, (1.60342, 38.01)),  # 1
    (0.5894, 0.0402, None),
    (1.8201, 0.0676, (1.72916, 54.68)),
    (-1.7383, 0.0024, None),
    (0.4099, 0.1216, (1.7725, 49.66)),  # 5
    (0.754, 0.0304, None),
    (4.9772, 0.0233, (1.58144, 40.75)),
    (0.3856, 0.1036, None),
    (0.0, 0.0996, None),  # 9: stop
    (-0.473, 0.0216, (1.6825, 44.65)),  # 10
    (4.6709, 0.0929, (1.72, 46.03)),
    (-0.7102, 0.002, None),
    (-1.6505, 0.0573, (1.7725, 49.66)),
    (-0.5942, 0.002, None),
    (3.5444, 0.0845, (1.7725, 49.66)),  # 15
    (-0.6641, 0.0255, (1.7552, 27.51)),
    (-4.3126, 0.7671, None),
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
