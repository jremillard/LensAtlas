"""US2920528A/table-1: camera lens, 6 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.99395, 0.11615, (1.713, 53.89)),  # 1
    (-3.09812, 0.0605, (1.59551, 39.2)),
    (3.28173, 0.00302, None),
    (0.3552, 0.1127, (1.6727, 32.23)),
    (0.26256, 0.1176, None),  # 5
    (0.0, 0.12003, None),  # 6: stop
    (-0.30759, 0.0484, (1.7847, 26.1)),
    (4.25209, 0.14779, (1.744, 44.9)),
    (-0.41018, 0.00302, None),
    (3.40194, 0.11494, (1.744, 44.9)),  # 10
    (-0.88584, 0.8022, None),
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
