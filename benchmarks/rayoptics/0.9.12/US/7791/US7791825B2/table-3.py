"""US7791825B2/table-3: camera lens, 8 elements, 100 mm, f/5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 277.72586
STOP = 8
EPD = 100 / 5.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.2957, 3.361, (1.88298688, 40.76)),  # 1
    (103.3874, 0.2, None),
    (40.0797, 3.8298, (1.61336019, 44.49)),
    (21.5114, 0.428354, None),
    (22.33, 4.3541, (1.5923998, 68.4)),  # 5
    (-532.7755, 1.379, (1.6377497, 42.41)),
    (25.5872, 7.37553, None),
    (0.0, 6.161456, None),  # 8: stop
    (-25.5872, 1.379, (1.6377497, 42.41)),
    (532.7755, 4.3541, (1.5923998, 68.4)),  # 10
    (-22.33, 1.642433, None),
    (-21.5114, 3.8298, (1.61336019, 44.49)),
    (-40.0797, 0.2, None),
    (-103.3874, 3.361, (1.88298688, 40.76)),
    (-40.2957, 126.90085, None),  # 15
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = OBJECT_DISTANCE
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
out["bf"] = first_order(lens).img_dist  # for the object at its distance
print(json.dumps(out))
