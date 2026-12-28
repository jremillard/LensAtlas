"""US6239919B1/embodiment-4: camera lens, 11 elements, 392 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 392 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 5.0, (1.5168, 64.1)),  # 1
    (0.0, 1.0, None),
    (187.1041, 20.1, (1.49782, 82.52)),
    (-746.4748, 0.6, None),
    (200.0582, 20.1, (1.49782, 82.52)),  # 5
    (-396.5666, 2.1, None),
    (-372.8865, 7.0, (1.787971, 47.47)),
    (357.8219, 106.4, None),
    (78.174, 4.6, (1.796681, 45.37)),
    (52.62, 17.0, (1.49782, 82.52)),  # 10
    (699.21, 24.59533, None),
    (-490.708, 2.5, (1.80384, 33.89)),
    (67.859, 4.45, None),
    (-227.924, 6.7, (1.805182, 25.41)),
    (-45.153, 2.3, (1.64, 60.03)),  # 15
    (155.456, 27.44354, None),
    (0.0, 1.3, None),  # 17: stop
    (263.755, 4.6, (1.6968, 55.6)),
    (-128.703, 2.24, None),
    (-58.397, 2.9, (1.80384, 33.89)),  # 20
    (-172.863, 0.6, None),
    (46400, 5.5, (1.64, 60.03)),
    (-66.68, 22.0, None),
    (0.0, 7.2, None),
    (0.0, 2.0, (1.5168, 64.1)),  # 25
    (0.0, 83.53862, None),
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
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
