"""US12681273B2/embodiment-8: wide-angle lens, 8 elements, 2.02 mm, f/2.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.02 / 2.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.7128, 0.8, (1.693, 53.2)),  # 1
    (1.6915, 1.28, None),
    (-11.2097, 0.8, (1.614, 25.7)),
    (-57.7174, 0.458, None),
    (0.0, 0.065, None),  # 5: stop
    (-9.3648, 1.178, (1.544, 55.9)),
    (-3.3615, 0.0, None),
    (0.0, 0.1, None),
    (-69.4748, 1.4, (1.804, 46.6)),
    (-3.4866, 0.869, None),  # 10
    (11.9927, 2.007, (1.772, 49.6)),
    (-3.2627, 0.005, (1.55, 43.9)),
    (-3.2627, 0.8, (1.946, 17.9)),
    (14.0712, 0.299, None),
    (5.7234, 1.475, (1.544, 55.9)),  # 15
    (-11.4132, 0.1, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 1.247, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (10.8552, 5.277425e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-2.03177, 3.37079e-02, -8.206949e-04, -4.049706e-05, 3.080869e-05, 1.351533e-05, 0.0, 0.0),
    3: (31.1662, -1.793638e-02, 6.81549e-03, -1.551786e-04, -6.885607e-05, 3.365818e-16, -1.38143e-18, -1.590097e-20),
    4: (90.0, 1.012287e-02, 3.095616e-02, -1.933312e-02, 1.387696e-02, -1.488117e-16, -1.545271e-18, -1.60485e-20),
    6: (77.5593, 1.147674e-02, 2.815044e-02, -2.086328e-02, 2.164476e-02, -1.48714e-16, -1.545274e-18, -1.604852e-20),
    7: (-0.81399, -2.816177e-03, 1.186841e-03, 5.300616e-04, 5.002257e-05, -1.522227e-16, -1.545521e-18, -1.604384e-20),
    15: (2.54127, -4.783102e-03, -4.604575e-04, -2.033507e-06, -6.457199e-06, -2.770639e-15, -2.671508e-18, -1.64856e-20),
    16: (-36.5298, 9.46152e-03, -8.651442e-04, -4.310939e-05, 2.790976e-06, 6.239353e-14, 1.061363e-17, -1.008045e-20),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 7: 13, 8: 15}  # number: front surface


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
