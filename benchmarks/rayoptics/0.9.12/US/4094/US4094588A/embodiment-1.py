"""US4094588A/embodiment-1: camera lens, 7 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.6147, 0.1158, (1.6204, 60.3)),  # 1
    (2.9052, 0.0019, None),
    (0.4738, 0.0777, (1.6935, 50.8)),
    (0.8002, 0.0468, None),
    (1.0617, 0.0203, (1.5814, 40.8)),  # 5
    (0.2764, 0.1845, None),
    (0.0, 0.1512, None),  # 7: stop
    (-0.2984, 0.0193, (1.7552, 27.5)),
    (15.8469, 0.116, (1.6935, 53.3)),
    (-0.5113, 0.0019, None),  # 10
    (-1.0617, 0.089, (1.8061, 40.9)),
    (-0.4676, 0.0023, None),
    (1.8784, 0.057, (1.6935, 50.8)),
    (-2.2973, 0.743, None),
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
