"""US9726857B2/embodiment-4: miniature camera lens, 6 elements, 5.64 mm, f/2.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.64 / 2.76

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.451, None),  # 1: stop
    (1.415, 0.768, (1.544, 55.9)),
    (-10.702, 0.039, None),
    (10.138, 0.24, (1.639, 23.5)),
    (2.047, 0.42, None),  # 5
    (22.16, 0.27, (1.544, 55.9)),
    (6.44, 0.808, None),
    (-1.82, 0.462, (1.639, 23.5)),
    (-1.835, 0.076, None),
    (-7.89, 0.35, (1.53, 55.8)),  # 10
    (-5.142, 0.368, None),
    (-3.381, 0.35, (1.544, 55.9)),
    (80.989, 0.6, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.227, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.15073, 1.4642e-02, -6.777e-03, 3.4777e-02, -3.6521e-02, 2.0143e-02, 0.0),
    3: (19.375, 1.074e-02, 1.5971e-01, -3.2804e-01, 3.4322e-01, -1.4485e-01, 0.0),
    4: (-49.081, -9.2295e-02, 3.7743e-01, -6.5307e-01, 6.7728e-01, -3.1982e-01, 0.0),
    5: (-0.513, -5.4122e-02, 3.894e-01, -5.2162e-01, 8.0347e-01, -4.61e-01, 0.0),
    6: (25.942, 1.0154e-01, 9.0921e-02, 1.2872e-02, 4.4461e-02, -7.9466e-02, 0.0),
    7: (8.5348, 1.1837e-01, 1.0854e-01, -1.6226e-01, 3.1892e-01, -2.0711e-01, 0.0),
    8: (0.0, -2.1207e-03, -3.369e-02, -8.0584e-03, 8.1617e-03, 5.8784e-03, -8.4192e-03),
    9: (0.0, -3.6662e-02, 2.0063e-03, 9.3315e-04, -2.6258e-04, 2.8218e-04, 0.0),
    10: (30.885, -8.573e-02, -3.588e-02, -8.3046e-03, 2.412e-02, -5.1175e-03, 8.5362e-04),
    11: (-11.23, 6.7516e-05, -6.9422e-02, 1.7778e-02, 4.7569e-03, -1.7338e-03, 0.0),
    12: (-11.827, -1.1807e-01, 8.6359e-02, -4.6432e-02, 1.2504e-02, -1.1675e-03, 0.0),
    13: (-44.06, -1.4347e-01, 8.2253e-02, -3.6962e-02, 1.043e-02, -1.9011e-03, 1.7305e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
