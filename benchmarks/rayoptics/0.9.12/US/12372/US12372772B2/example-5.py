"""US12372772B2/example-5: wide-angle lens, 6 elements, 0.886 mm, f/8.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 11.192
STOP = 8
EPD = 0.886 / 8.78

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.35, (1.88299, 40.78)),  # 1
    (0.9622, 0.3873, None),
    (0.0, 0.35, (1.48749, 70.24)),
    (0.0, 0.035, None),
    (0.0, 0.3, (1.88299, 40.78)),  # 5
    (1.0228, 0.9356, (1.68893, 31.07)),
    (-1.5544, 0.5732, None),
    (0.0, 0.035, None),  # 8: stop
    (0.0, 0.7723, (1.43875, 94.66)),
    (-1.0783, 0.1, None),  # 10
    (-3.2415, 0.647, (1.59522, 67.73)),
    (-0.6935, 0.3, (2.00069, 25.46)),
    (-1.2093, 0.3974, None),
    (0.0, 1.25, (1.55919, 53.9)),
    (0.0, 1.25, (1.55919, 53.9)),  # 15
    (0.0, 0.4, (1.47144, 65.41)),
    (0.0, 0.0142, None),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(build()).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
