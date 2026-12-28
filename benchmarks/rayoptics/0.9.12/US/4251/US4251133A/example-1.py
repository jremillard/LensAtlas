"""US4251133A/example-1: camera lens, 6 elements, 1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.1419, 0.0374, (1.51633, 64.1)),  # 1
    (-0.3945, 0.0319, None),
    (-0.3455, 0.0152, (1.7552, 27.5)),
    (-0.8908, 0.0011, None),
    (0.299, 0.0327, (1.51633, 64.1)),  # 5
    (2.8154, 0.2173, None),
    (0.0879, 0.0117, (1.58913, 61.1)),
    (0.0795, 0.0507, None),
    (0.346, 0.0075, (1.7552, 27.5)),  # 9: stop
    (0.0, 0.0061, (1.713, 53.9)),  # 10
    (0.1777, 0.3829, None),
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
