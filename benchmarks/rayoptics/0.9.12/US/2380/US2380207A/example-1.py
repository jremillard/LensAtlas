"""US2380207A/example-1: camera lens, 5 elements, 100 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 100 / 5.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16, 4.8, (1.498, 67)),  # 1
    (-51.3, 1.3, (1.656, 40.5)),
    (49.3, 9.0, None),
    (0.0, 12.1, None),  # 4: stop
    (-11, 1.0, (1.5, 61.6)),  # 5
    (-73.4, 1.5, (1.755, 47.2)),
    (-30.8, 0.05, None),
    (508, 1.2, (1.755, 47.2)),
    (-79.8, 53.2, None),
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
