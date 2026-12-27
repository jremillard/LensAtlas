"""US9411133B1/embodiment-10: miniature camera lens, 5 elements, 5.38 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.38 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.36, None),  # 1: stop
    (1.559, 0.683, (1.544, 55.9)),
    (51.241, 0.04, None),
    (3.732, 0.438, (1.634, 23.8)),
    (1.493, 0.402, None),  # 5
    (9.507, 0.319, (1.544, 55.9)),
    (-82.417, 0.88, None),
    (-2.158, 0.415, (1.544, 55.9)),
    (-2.129, 0.24, None),
    (10.48, 0.364, (1.634, 23.8)),  # 10
    (3.325, 0.7, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.703, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.07386, -3.174e-03, 3.5648e-02, -4.5503e-02, -3.6188e-02, 8.6312e-02, -4.0934e-02, 0.0),
    3: (-90.0, -6.0369e-02, 1.436e-01, -8.6641e-02, -2.1269e-02, 4.1585e-02, -1.9558e-02, 0.0),
    4: (-46.096, -1.1147e-01, 2.0409e-01, 3.2756e-02, -2.5326e-01, 1.9645e-01, -5.2856e-02, 0.0),
    5: (-5.901, -6.3352e-02, 2.2776e-01, -2.3686e-01, 5.8897e-01, -6.3571e-01, 2.5615e-01, 0.0),
    6: (-90.0, -2.9902e-01, 5.9401e-01, -1.7728e+00, 4.9037e+00, -6.5923e+00, 4.2448e+00, -1.0781e+00),
    7: (20.0, -1.4325e-01, 2.075e-01, -1.3892e-01, 6.0949e-01, -6.2432e-01, 1.8408e-01, 0.0),
    8: (-11.65, -1.4294e-01, 1.3965e-01, -7.0446e-02, 3.6697e-02, -2.4991e-02, 1.0121e-02, -1.7097e-03),
    9: (0.35889, 4.1185e-02, -1.5228e-01, 2.8529e-01, -2.0162e-01, 6.9491e-02, -1.1659e-02, 7.1893e-04),
    10: (-37.416, -3.4929e-01, 9.621e-02, 4.0474e-02, -2.4638e-02, 4.6654e-03, -3.4958e-04, 1.1138e-05),
    11: (-28.637, -2.9034e-01, 1.5588e-01, -6.4132e-02, 1.9477e-02, -4.3998e-03, 8.4542e-04, -7.7827e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
