"""US11194150B2/example-4: wide-angle lens, 5 elements, 0.637 mm, f/4.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 8.0
STOP = 3
EPD = 0.637 / 4.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.3961, (1.88299, 40.78)),  # 1
    (0.5, 0.4226, None),
    (0.0, 0.0, None),  # 3: stop
    (0.0, 0.8068, (1.59551, 39.24)),
    (-0.778, 0.1, None),  # 5
    (35.216, 0.4413, (1.497, 81.54)),
    (-1.382, 0.1, None),
    (1.995, 0.6581, (1.53775, 74.7)),
    (-0.953, 0.25, (1.95906, 17.47)),
    (-3.235, 0.4046, None),  # 10
    (0.0, 0.7, (2.001, 29.13)),
    (0.0, 0.35, (1.51633, 64.06)),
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
# From surface 10, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(build()).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[9:-1])
)
print(json.dumps(out))
