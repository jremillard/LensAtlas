"""US3451745A/example-1: camera lens, 7 elements, 100 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 1.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (110, 10.0, (1.80416, 46.6)),  # 1
    (588.748, 0.2, None),
    (51.6, 14.5, (1.79446, 45.4)),
    (100.426, 3.5, None),
    (119, 3.0, (1.71736, 29.5)),  # 5
    (32.792, 16.0, None),
    (0.0, 16.5, None),  # 7: stop
    (-36.5, 2.0, (1.68893, 31.1)),
    (131.5, 20.0, (1.77252, 49.6)),
    (-56.806, 0.2, None),  # 10
    (-160, 8.5, (1.77252, 49.6)),
    (-74.352, 0.2, None),
    (122, 9.5, (1.77252, 49.6)),
    (2092.573, 63.4373, None),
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
