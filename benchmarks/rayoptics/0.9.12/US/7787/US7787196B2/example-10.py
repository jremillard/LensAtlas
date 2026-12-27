"""US7787196B2/example-10: telephoto lens, 5 elements, 17.9 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 17.9 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (7.05, 4.51, (1.5168, 64.2)),
    (-53.85, 0.81, None),
    (-13.25, 4.09, (1.9229, 18.9)),
    (-27.13, 0.5, None),  # 5
    (17.37, 3.0, (1.713, 53.9)),
    (-57.0, 2.54, None),
    (-5.06, 0.91, (1.9229, 18.9)),
    (-10.1, 1.74, (1.883, 40.8)),
    (-10.05, 2.37, None),  # 10
    (0.0, 0.9, (1.5231, 54.5)),
    (0.0, 1.0, None),
]

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
# From surface 10, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(lens).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[9:-1])
)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
