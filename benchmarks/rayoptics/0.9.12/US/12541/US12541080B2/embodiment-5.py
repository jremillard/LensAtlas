"""US12541080B2/embodiment-5: telephoto lens, 4 elements, 18.29 mm, f/3.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 18.29 / 3.58

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.65, None),  # 1: stop
    (4.5759, 1.579, (1.545, 56.1)),
    (-31.6782, 0.48, None),
    (-3.0395, 1.294, (1.581, 40.9)),
    (-20.8124, 0.736, None),  # 5
    (2.6974, 0.992, (1.545, 56.1)),
    (3.3062, 0.317, None),
    (0.0, 0.457, None),
    (-16.8798, 0.873, (1.66, 20.4)),
    (-14.3478, 6.411, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 5.711, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.582688, 5.9209059e-04, -5.2457203e-05, -5.7287339e-05, 1.5212522e-05, -2.3934291e-06, 7.9429732e-08, 0.0),
    3: (61.3246, 1.1269413e-02, -3.3332326e-03, 6.4755958e-04, -7.5631061e-05, 2.5028321e-06, -1.4385882e-07, 3.3545549e-08),
    4: (-9.23614, 9.6087453e-03, -3.5029121e-03, 1.0437721e-03, -2.2445076e-04, 3.4864898e-05, -3.5578335e-06, 1.7536396e-07),
    5: (49.7318, 8.5849364e-03, -8.9874746e-04, -5.4391621e-04, 2.3541327e-04, -3.9298553e-05, 3.2212525e-06, -1.0292131e-07),
    6: (-5.42758, -1.2796773e-02, 6.0871867e-03, -1.5217425e-03, -8.8932059e-05, 1.1493457e-04, -2.0939192e-05, 1.3291107e-06),
    7: (-10.9571, -2.8345588e-02, 1.6325144e-02, -5.7968838e-03, 1.2239989e-03, -1.6340031e-04, 1.5551001e-05, -9.5002325e-07),
    9: (-16.8855, -4.0585038e-02, 1.5095531e-02, -4.2486616e-03, 6.7292541e-04, -6.1371381e-05, 4.4648462e-06, -5.0202693e-07),
    10: (-99.0, -2.0932339e-02, 7.1750539e-03, -2.0843359e-03, 3.6917695e-04, -3.5474431e-05, 1.0116574e-06, 4.8413197e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9}  # number: front surface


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
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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
