"""US10426323B2/example-2: wide-angle lens, 3 elements, 1 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 8.47
STOP = 5
EPD = 1 / 5.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.318, (1.883, 40.8)),  # 1
    (0.0, 0.133, None),
    (-0.847, 1.152, (1.90043, 37.4)),
    (-1.647, 0.0, None),
    (0.0, 0.318, None),  # 5: stop
    (1.364, 1.069, (1.7725, 49.6)),
    (-1.228, 0.318, (1.95906, 17.5)),
    (-2.761, 0.212, None),
    (0.0, 0.212, (1.51633, 64.1)),
    (0.0, 0.302, None),  # 10
    (0.0, 0.847, (1.51633, 64.1)),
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
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(build()).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[7:-1])
)
print(json.dumps(out))
