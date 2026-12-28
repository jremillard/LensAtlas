"""US3376091A/table-1: wide-angle lens, 8 elements, 100 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 5.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (122.75, 7.04, (1.4645, 65.8)),  # 1
    (25.49, 14.65, None),
    (34.89, 13.0, (1.717, 47.9)),
    (20.9, 16.48, (1.61405, 55.1)),
    (-21.48, 1.48, (1.56138, 45.3)),  # 5
    (360.27, 1.48, None),
    (0.0, 1.48, None),  # 7: stop
    (-1052.61, 1.48, (1.56883, 56)),
    (23.84, 14.27, (1.61375, 56.3)),
    (-16.29, 12.89, (1.70181, 41.1)),  # 10
    (-34.74, 12.04, None),
    (-25.98, 4.27, (1.52015, 63.6)),
    (-128.32, 68.46, None),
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
