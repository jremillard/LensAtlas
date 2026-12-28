"""US3741630A/embodiment-1: camera lens, 10 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.8788, 0.3404, (1.5891, 61)),  # 1
    (2.5106, 2.383, None),
    (8.4135, 0.5167, (1.7847, 25.6)),
    (18.4891, 0.2432, (1.5891, 61)),
    (2.155, 1.7556, None),  # 5
    (-37.9278, 0.1945, (1.67, 57.3)),
    (2.155, 0.5957, (1.6668, 33)),
    (12.2238, 1.0057, None),
    (18.9741, 0.2432, (1.7865, 50.1)),
    (1.3584, 0.8377, (1.6032, 42.3)),  # 10
    (-5.6012, 1.521, None),
    (0.0, 0.0, None),  # 12: stop
    (-7.7271, 0.5678, (1.5173, 69.3)),
    (-3.1809, 0.0243, None),
    (3.3374, 0.1824, (1.9229, 20.9)),  # 15
    (2.0547, 0.6237, (1.5173, 69.3)),
    (-3.6401, 4.5855, None),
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
