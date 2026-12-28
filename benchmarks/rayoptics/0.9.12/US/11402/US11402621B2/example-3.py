"""US11402621B2/example-3: camera lens, 8 elements, 1 mm, f/5.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 22.0
STOP = 10
EPD = 1 / 5.01

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2249, (1.768, 71.7)),  # 1
    (0.0, 0.1799, None),
    (3.1536, 0.2788, (2.001, 29.13)),
    (1.1244, 0.2432, None),
    (7.7077, 0.2788, (2.001, 29.13)),  # 5
    (1.4338, 0.1529, None),
    (0.0, 0.9894, (2.001, 29.13)),
    (-1.4338, 0.7466, (1.56384, 60.67)),
    (-1.8385, 0.6836, None),
    (0.0, 0.0315, None),  # 10: stop
    (0.0, 1.1693, (1.88299, 40.78)),
    (1.6353, 1.3402, (1.5186, 69.89)),
    (-1.4338, 0.0899, None),
    (3.3866, 0.8995, (1.62041, 60.29)),
    (-1.6353, 0.2878, (2.00069, 25.46)),  # 15
    (-3.6006, 0.4028, None),
    (0.0, 2.2937, (1.5592, 53.92)),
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
