"""US11402621B2/example-6: camera lens, 7 elements, 1 mm, f/5.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 22.0
STOP = 10
EPD = 1 / 5.02

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2193, (1.768, 71.7)),  # 1
    (0.0, 0.1754, None),
    (5.0747, 0.2719, (2.001, 29.13)),
    (1.0965, 0.2643, None),
    (6.7932, 0.2632, (2.001, 29.13)),  # 5
    (1.8667, 0.1316, None),
    (0.0, 1.0527, (1.90265, 35.72)),
    (-1.1439, 0.8685, (1.5186, 69.89)),
    (-3.1334, 0.8772, None),
    (0.0, 0.0307, None),  # 10: stop
    (0.0, 2.5439, (1.43875, 94.66)),
    (-1.6676, 0.1404, None),
    (2.4422, 0.8685, (1.62041, 60.29)),
    (-1.5948, 0.2895, (2.00069, 25.46)),
    (-7.7774, 0.4298, None),  # 15
    (0.0, 2.1492, (1.5592, 53.92)),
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
