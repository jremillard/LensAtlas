"""US5757555A/table-6: camera lens, 7 elements, 392 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 392 / 4.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (179.9097, 4.0, (1.796681, 45.37)),  # 1
    (124.3145, 14.0, (1.49782, 82.52)),
    (-1110.6798, 91.9, None),
    (78.2074, 2.9, (1.79631, 40.9)),
    (57.4916, 13.0, (1.49782, 82.52)),  # 5
    (132.1039, 66.53923, None),
    (-131.3538, 5.0, (1.69911, 27.83)),
    (-59.0345, 3.0, (1.531721, 48.97)),
    (82.1713, 24.72125, None),
    (0.0, 2.0, None),  # 10: stop
    (201.605, 5.0, (1.49782, 82.52)),
    (-133.4782, 160.7871, None),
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
