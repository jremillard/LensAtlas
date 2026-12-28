"""US2548569A/example-1: camera lens, 8 elements, 100 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (196.1, 37.6, (1.755, 47.2)),  # 1
    (-496, 13.7, (1.501, 56.5)),
    (76.2, 6.1, None),
    (93.95, 14.4, (1.617, 38.5)),
    (57.38, 148.9, None),  # 5
    (0.0, 22.0, None),  # 6: stop
    (410.2, 20.5, (1.734, 51.1)),
    (-243.4, 6.8, None),
    (2139, 27.3, (1.517, 64.5)),
    (-82.91, 9.6, (1.689, 30.9)),  # 10
    (-128.1, 15.6, None),
    (128.1, 29.3, (1.501, 56.5)),
    (-81.25, 9.8, (1.649, 33.8)),
    (282.5, 109.0, None),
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
