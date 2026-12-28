"""US2105799A/example-1: camera lens, 5 elements, 1 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.4323, 0.05717, (1.589, 61.2)),  # 1
    (-12.234, 0.00407, None),
    (0.5424, 0.0407, (1.6375, 56.1)),
    (0.8521, 0.04884, None),
    (-0.7238, 0.01647, (1.6045, 37.8)),  # 5
    (0.3293, 0.04179, None),
    (0.0, 0.03999, None),  # 7: stop
    (-2.0391, 0.02849, (1.5145, 54.7)),
    (0.3905, 0.07442, (1.6025, 59.5)),
    (-0.3935, 0.8186, None),  # 10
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
