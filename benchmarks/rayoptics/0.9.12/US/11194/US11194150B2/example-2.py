"""US11194150B2/example-2: wide-angle lens, 5 elements, 0.717 mm, f/4.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 8.0
STOP = 5
EPD = 0.717 / 4.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.4124, (1.88299, 40.78)),  # 1
    (0.5, 0.2376, None),
    (0.0, 0.4769, (2.001, 29.13)),
    (0.0, 0.035, None),
    (0.0, 0.0, None),  # 5: stop
    (0.0, 0.667, (1.6393, 44.87)),
    (-0.832, 0.2015, None),
    (10.216, 0.5143, (1.43875, 94.66)),
    (-1.304, 0.2313, None),
    (3.125, 0.7137, (1.497, 81.54)),  # 10
    (-0.953, 0.25, (1.92286, 18.9)),
    (-2.382, 0.4326, None),
    (0.0, 0.7, (2.001, 29.13)),
    (0.0, 0.35, (1.51633, 64.06)),
    (0.0, 0.0, None),  # 15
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(build()).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
print(json.dumps(out))
