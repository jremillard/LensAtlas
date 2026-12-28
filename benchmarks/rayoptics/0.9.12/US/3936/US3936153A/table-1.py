"""US3936153A/table-1: camera lens, 5 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.3437, 0.0441, (1.5714, 53)),  # 1
    (0.4709, 0.3538, None),
    (0.6206, 0.28, (1.6583, 58.5)),
    (-1.8643, 0.1661, None),
    (0.0, 0.1521, None),  # 5: stop
    (-0.4012, 0.0379, (1.6889, 31.2)),
    (2.393, 0.0283, None),
    (-1.4595, 0.067, (1.72, 50.3)),
    (-0.4496, 0.0029, None),
    (2.4019, 0.068, (1.6204, 60.3)),  # 10
    (-1.1931, 1.06, None),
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
