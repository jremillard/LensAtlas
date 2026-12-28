"""US2502508A/example-1: camera lens, 4 elements, 1 mm, f/2.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1 / 2.67

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.3774, 0.081, (1.6225, 60.4)),  # 1
    (-6.0607, 0.059, None),
    (0.0, 0.05, None),  # 3: stop
    (-0.5556, 0.038, (1.62266, 36)),
    (0.303, 0.114, None),  # 5
    (1.0106, 0.09, (1.6138, 57.5)),
    (-0.2334, 0.03, (1.51414, 56.5)),
    (-0.5379, 0.763, None),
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
