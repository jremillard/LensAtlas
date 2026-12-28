"""US2310502A/example-1: camera lens, 4 elements, 1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.07, 0.11, (1.613, 59.4)),  # 1
    (10, 0.01, None),
    (0.5263, 0.252, (1.613, 59.4)),
    (3.509, 0.011, None),
    (-26.32, 0.21, (1.749, 27.8)),  # 5
    (0.3194, 0.156, None),
    (0.0, 0.04, None),  # 7: stop
    (0.5814, 0.11, (1.644, 48.3)),
    (-1.253, 0.3966, None),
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
