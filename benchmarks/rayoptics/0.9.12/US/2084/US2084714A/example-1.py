"""US2084714A/example-1: camera lens, 4 elements, 1 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.3242, 0.0599, (1.6202, 60)),  # 1
    (-5.798, 0.0655, None),
    (-0.585, 0.0288, (1.5785, 42.3)),
    (0.2761, 0.0655, None),  # 4: stop
    (-5.798, 0.0215, (1.5315, 49.1)),  # 5
    (0.2618, 0.0879, (1.6202, 60)),
    (-0.4236, 0.8197, None),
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
