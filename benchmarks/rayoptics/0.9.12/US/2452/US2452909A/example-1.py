"""US2452909A/example-1: camera lens, 6 elements, 1 mm, f/6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 6.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.4184, 0.0161, (1.518, 60.3)),  # 1
    (-1.477, 0.01, (1.699, 30.5)),
    (2.286, 0.001, None),
    (0.1913, 0.0201, (1.518, 60.3)),
    (0.8582, 0.1205, None),  # 5
    (-2.51, 0.01, (1.699, 30.5)),
    (0.1446, 0.0573, None),
    (0.0, 0.06, None),  # 8: stop
    (0.3464, 0.0251, (1.579, 40.4)),
    (-0.2279, 0.008, (1.623, 60.3)),  # 10
    (-2.174, 0.547, None),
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
