"""US10203484B2/embodiment-2: camera lens, 6 elements, 3.22 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.22 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.50383959, 1.333, (1.806, 40.73)),  # 1
    (2.760266226, 2.118, None),
    (952.4680298, 1.654, (2.002, 19.32)),
    (-10.33767361, 0.348, None),
    (-5.848965726, 4.36, (1.806, 40.73)),  # 5
    (-5.720412939, 0.2, None),
    (0.0, 1.178, None),  # 7: stop
    (22.21817872, 2.783, (1.593, 68.62)),
    (-3.127070653, 0.01, None),
    (-3.127070653, 1.158, (2.002, 19.32)),  # 10
    (-5.833948357, 1.178, None),
    (150.2215993, 1.504, (1.593, 68.62)),
    (-11.09936717, 2.15, None),
    (0.0, 1.0, (1.517, 64.13)),
    (0.0, 3.005, None),  # 15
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
