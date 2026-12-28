"""US7054076B2/table-3: camera lens, 6 elements, 10 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 10 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.172, 1.07, (1.788, 47.47)),  # 1
    (48.384, 0.161, None),
    (4.449, 1.423, (1.744, 44.72)),
    (0.0, 0.718, (1.717, 29.51)),
    (2.87, 0.369, None),  # 5
    (0.0, 0.435, None),  # 6: stop
    (-5.214, 0.694, (1.673, 32.21)),
    (7.935, 1.196, (1.744, 44.72)),
    (-7.935, 0.126, None),
    (15.546, 2.26, (1.713, 53.83)),  # 10
    (-15.546, 5.1212, None),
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
