"""US3410632A/table-2: camera lens, 7 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 9
EPD = 100 / 4

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (209.46, 15.7, 1.62287),  # 1
    (0.0, 0.35, None),
    (313.89, 6.28, 1.51871),
    (37.09, 40.47, None),
    (378.93, 17.44, 1.70586),  # 5
    (-209.46, 0.35, None),
    (54.12, 17.79, 1.70189),
    (52.69, 5.306, None),
    (0.0, 4.114, None),  # 9: stop
    (-94.38, 2.79, 1.70442),  # 10
    (44.8, 12.21, 1.62287),
    (-63.29, 0.35, None),
    (-302.86, 6.98, 1.6966),
    (-80.32, 130.3529, None),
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
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
print(json.dumps(out))
