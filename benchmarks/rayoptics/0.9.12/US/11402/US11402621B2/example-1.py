"""US11402621B2/example-1: camera lens, 8 elements, 1 mm, f/4.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 21.0
STOP = 10
EPD = 1 / 4.99

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2092, (1.768, 71.7)),  # 1
    (0.0, 0.1673, None),
    (2.1636, 0.251, (2.001, 29.13)),
    (0.7973, 0.2677, None),
    (12.6576, 0.2845, (2.001, 29.13)),  # 5
    (1.2868, 0.1422, None),
    (0.0, 0.7613, (2.001, 29.13)),
    (-1.4574, 0.753, (1.5168, 64.13)),
    (-1.2307, 0.8366, None),
    (0.0, 0.0293, None),  # 10: stop
    (0.0, 1.2884, (1.88299, 40.78)),
    (2.095, 1.1044, (1.51633, 64.05)),
    (-1.4298, 0.1088, None),
    (2.1636, 0.753, (1.5168, 64.2)),
    (-1.521, 0.3849, (2.00069, 25.46)),  # 15
    (-4.594, 0.3598, None),
    (0.0, 2.0916, (1.5592, 53.92)),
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
