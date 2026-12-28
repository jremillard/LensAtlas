"""US3502393A/table-1: camera lens, 6 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 100 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.547, 3.5, (1.51633, 64.1)),  # 1
    (-400.409, 1.5, None),
    (-78.028, 1.0, (1.76182, 26.5)),
    (219.828, 1.5, None),
    (28.091, 3.2, (1.51276, 59.76)),  # 5
    (174.583, 20.0, None),
    (203.294, 2.0, (1.53256, 46)),
    (-80.194, 10.0, None),
    (0.0, 0.5, None),  # 9: stop
    (-16.25, 1.2, (1.5927, 35.8)),  # 10
    (-9.85, 0.8, (1.67, 57.3)),
    (-146.469, 28.9661, None),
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
