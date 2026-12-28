"""US4154508A/embodiment-2: telephoto lens, 6 elements, 300 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 300 / 4.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (106, 11.0, (1.48606, 81.9)),  # 1
    (-151, 4.0, None),
    (-144, 3.0, (1.744, 44.9)),
    (130, 12.0, (1.6393, 45)),
    (650, 1.0, None),  # 5
    (95, 7.7, (1.48606, 81.9)),
    (878.8, 69.3, None),
    (0.0, 50.0, None),  # 8: stop
    (-43, 1.0, (1.62041, 60.3)),
    (150, 3.5, (1.62004, 36.3)),  # 10
    (-104.82, 70.0535, None),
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
