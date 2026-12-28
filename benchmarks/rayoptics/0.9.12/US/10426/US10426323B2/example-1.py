"""US10426323B2/example-1: wide-angle lens, 3 elements, 1 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 9.14
STOP = 5
EPD = 1 / 5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.343, (1.883, 40.8)),  # 1
    (0.0, 0.143, None),
    (-0.96, 0.844, (1.89286, 20.4)),
    (-1.688, 0.0, None),
    (0.0, 0.343, None),  # 5: stop
    (1.962, 0.631, (1.883, 40.8)),
    (-0.96, 0.4, (1.89286, 20.4)),
    (-2.046, 0.571, None),
    (0.0, 1.143, (1.51633, 64.1)),
    (0.0, 0.0, None),  # 10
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
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(build()).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[7:-1])
)
print(json.dumps(out))
