"""US2601369A/example-1: camera lens, 4 elements, 1 mm, f/2.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1 / 2.67

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.3509, 0.13, (1.657, 50.8)),  # 1
    (0.0, 0.04, None),
    (-0.7752, 0.02, (1.6535, 33.5)),
    (0.3012, 0.01988, None),
    (0.0, 0.03012, None),  # 5: stop
    (2.8571, 0.02, (1.7, 41.2)),
    (0.207, 0.143, (1.744, 44.7)),
    (-0.5474, 0.7947, None),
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
