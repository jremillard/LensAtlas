"""US11402621B2/example-7: camera lens, 7 elements, 1 mm, f/4.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 26.0
STOP = 10
EPD = 1 / 4.98

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2593, (1.768, 71.7)),  # 1
    (0.0, 0.2074, None),
    (3.3095, 0.3111, (2.001, 29.13)),
    (1.06, 0.3319, None),
    (9.9078, 0.3111, (2.001, 29.13)),  # 5
    (2.5337, 0.1348, None),
    (0.0, 1.1409, (2.001, 29.13)),
    (-1.2964, 1.2239, (1.58144, 40.75)),
    (-10.4357, 0.4563, None),
    (0.0, 0.0363, None),  # 10: stop
    (0.0, 3.1114, (1.58913, 61.13)),
    (-2.1199, 0.1037, None),
    (2.9662, 0.8401, (1.5186, 69.89)),
    (-1.7227, 0.4978, (1.92286, 20.88)),
    (-3.7047, 0.4024, None),  # 15
    (0.0, 2.541, (1.5592, 53.92)),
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(build()).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))
