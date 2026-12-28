"""US2682198A/example-1: camera lens, 6 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (60.9, 11.0, (1.6968, 56.1)),  # 1
    (179.3, 1.5, None),
    (53.67, 12.5, (1.7445, 45.8)),
    (176.4, 3.5, (1.617, 36.6)),
    (28.74, 8.448, None),  # 5
    (0.0, 9.052, None),  # 6: stop
    (-27.89, 3.5, (1.689, 30.9)),
    (-350.7, 13.0, (1.734, 51.1)),
    (-37.9, 1.3, None),
    (184.8, 10.2, (1.6968, 56.1)),  # 10
    (-121.3, 71.8, None),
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
