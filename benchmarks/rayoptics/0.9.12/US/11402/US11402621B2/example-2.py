"""US11402621B2/example-2: camera lens, 8 elements, 1 mm, f/5.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 25.0
STOP = 10
EPD = 1 / 5.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.247, (1.768, 71.7)),  # 1
    (0.0, 0.1976, None),
    (2.7169, 0.2964, (2.0509, 26.94)),
    (1.2053, 0.3557, None),
    (-99.9066, 0.2964, (2.001, 29.13)),  # 5
    (2.0945, 0.1482, None),
    (-99.9066, 1.1954, (2.001, 29.13)),
    (-1.2883, 1.1954, (1.58144, 40.75)),
    (-4.8143, 0.988, None),
    (0.0, 0.0346, None),  # 10: stop
    (0.0, 2.0056, (1.51633, 64.05)),
    (-1.641, 1.0373, (1.92286, 20.88)),
    (-1.8781, 0.0988, None),
    (2.4136, 0.8003, (1.5168, 69.89)),
    (-1.641, 0.4742, (1.92286, 20.88)),  # 15
    (-7.7416, 0.4564, None),
    (0.0, 2.4205, (1.5592, 53.92)),
    (0.0, 0.0, None),
]


def build(distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(build()).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))
