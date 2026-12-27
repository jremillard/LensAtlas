"""US10203484B2/embodiment-4: camera lens, 6 elements, 3.424 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.424 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (28.44749113, 3.743, (1.646, 53.81)),  # 1
    (3.467764375, 3.045, None),
    (-85.77732511, 3.507, (2.003, 19.32)),
    (-16.08019123, 0.559, None),
    (-6.023474643, 5.0, (1.622, 59.37)),  # 5
    (-6.662393423, 0.05, None),
    (0.0, 0.514, None),  # 7: stop
    (10.55942956, 5.0, (1.593, 68.62)),
    (-4.890551494, 0.116, None),
    (-4.752212769, 1.0, (2.003, 19.32)),  # 10
    (-10.79771251, 0.05, None),
    (11.79403333, 3.533, (1.593, 68.62)),
    (-20.73414644, 0.409, None),
    (0.0, 1.0, (1.517, 64.13)),
    (0.0, 4.147, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
