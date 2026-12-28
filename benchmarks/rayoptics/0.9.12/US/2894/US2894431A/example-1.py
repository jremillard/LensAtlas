"""US2894431A/example-1: camera lens, 7 elements, 100 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 1.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (97, 12.6, (1.613, 59.5)),  # 1
    (456.3, 1.3, None),
    (54.5, 24.0, (1.613, 59.5)),
    (0.0, 4.0, (1.5704, 48.1)),
    (33.3, 12.1, None),  # 5
    (0.0, 13.0, None),  # 6: stop
    (-46.2, 5.4, (1.6545, 33.8)),
    (63.9, 26.2, (1.62, 60)),
    (-63.9, 0.6, None),
    (97, 9.1, (1.62, 60)),  # 10
    (0.0, 0.6, None),
    (136.85, 26.9, (1.62, 60)),
    (-276.9, 45.776, None),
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
