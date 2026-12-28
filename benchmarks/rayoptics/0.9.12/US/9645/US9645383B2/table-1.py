"""US9645383B2/table-1: wide-angle lens, 6 elements, 1 mm, f/7.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 14.0305
STOP = 6
EPD = 1 / 7.18

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.90217, 0.4677, (1.88299, 40.78)),  # 1
    (1.23352, 0.7666, None),
    (-4.26411, 0.4209, (2.001, 29.13)),
    (0.90965, 1.2954, (1.80809, 22.76)),
    (-3.34394, 0.6461, None),  # 5
    (0.0, 0.0, None),  # 6: stop
    (0.0, 0.8817, (1.48749, 70.24)),
    (-1.52465, 0.1169, None),
    (0.0, 1.0267, (1.59522, 67.73)),
    (-0.97278, 0.4092, (1.84666, 23.78)),  # 10
    (-1.86372, 0.4553, None),
    (0.0, 3.5076, (1.55919, 53.9)),
    (0.0, 0.3508, (1.51633, 64.06)),
    (0.0, 0.0584, None),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(build()).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
