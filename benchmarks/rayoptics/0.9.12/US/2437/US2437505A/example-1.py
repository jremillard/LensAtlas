"""US2437505A/example-1: camera lens, 4 elements, 1 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.3478, 0.0756, (1.623, 60.3)),  # 1
    (-0.4201, 0.0252, (1.699, 30.3)),
    (4.97, 0.0406, None),
    (0.0, 0.04, None),  # 4: stop
    (0.2344, 0.0867, (1.547, 45.8)),  # 5
    (-0.6301, 0.0302, (1.613, 57.6)),
    (0.1437, 0.5253, None),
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
