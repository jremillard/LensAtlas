"""US4063802A/embodiment-1: camera lens, 5 elements, 100 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 2.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (59.514, 7.34, (1.72, 50.25)),  # 1
    (387.226, 0.18, None),
    (31.522, 12.26, (1.623, 58.14)),
    (64.95, 4.1, None),
    (145.777, 1.65, (1.7847, 25.71)),  # 5
    (21.474, 10.0, None),
    (0.0, 10.05, None),  # 7: stop
    (174.254, 8.94, (1.7, 48.08)),
    (-21.424, 1.06, (1.583, 59.36)),
    (-163.873, 51.807, None),  # 10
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
