"""US2186621A/example-2: camera lens, 8 elements, 100 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 1.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (65.16, 9.3, (1.6689, 48.8)),  # 1
    (322.58, 0.23, None),
    (35.86, 11.1, (1.6689, 48.8)),
    (77.31, 7.4, (1.4645, 65.7)),
    (0.0, 1.9, (1.7219, 28.7)),  # 5
    (23.38, 15.56, None),
    (914, 3.04, (1.5325, 46.2)),  # 7: stop
    (53.13, 19.92, (1.6689, 48.8)),
    (-22.09, 2.37, (1.6043, 56.3)),
    (-227.7, 0.1, None),  # 10
    (272.8, 4.5, (1.6689, 48.8)),
    (0.0, 42.5861, None),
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
