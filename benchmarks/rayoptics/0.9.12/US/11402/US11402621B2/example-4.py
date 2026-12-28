"""US11402621B2/example-4: camera lens, 8 elements, 1 mm, f/5.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 23.0
STOP = 10
EPD = 1 / 5.01

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2255, (1.768, 71.7)),  # 1
    (0.0, 0.1804, None),
    (3.5508, 0.2797, (2.001, 29.13)),
    (1.1277, 0.2526, None),
    (5.1061, 0.2797, (2.001, 29.13)),  # 5
    (1.438, 0.1534, None),
    (90.2148, 0.9924, (2.0509, 26.94)),
    (9.0207, 0.7397, (2.001, 29.13)),
    (-1.8043, 0.7217, None),
    (0.0, 0.0316, None),  # 10: stop
    (0.0, 1.1728, (1.88299, 40.78)),
    (1.6402, 1.3532, (1.5186, 69.89)),
    (-1.3753, 0.0902, None),
    (4.5254, 0.8841, (1.62041, 60.29)),
    (-1.2888, 0.3067, (2.00069, 25.46)),  # 15
    (-2.8152, 0.406, None),
    (0.0, 2.3005, (1.5592, 53.92)),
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
