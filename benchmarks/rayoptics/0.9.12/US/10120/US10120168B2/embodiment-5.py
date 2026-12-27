"""US10120168B2/embodiment-5: camera lens, 4 elements, 10.911 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 10.911 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.343, None),  # 1: stop
    (4.694993186, 1.194, (1.544, 55.96)),
    (10.35463548, 0.025, None),
    (6.285292027, 0.4, (1.66, 20.4)),
    (3.675922393, 0.058, None),  # 5
    (4.420467862, 2.247, (1.544, 55.96)),
    (-86.65974014, 4.107, None),
    (-8.159088928, 1.343, (1.66, 20.4)),
    (9.199210844, 0.116, None),
    (0.0, 0.5, (1.517, 64.13)),  # 10
    (0.0, 1.005, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-11.33869, 1.166582e-02, -2.418735e-03, 3.055429e-04, -3.441749e-05, 1.65497e-06, -3.731149e-09, -1.356047e-09),
    3: (0.0, 1.503183e-02, -5.999387e-03, 7.107695e-04, -4.13542e-05, 7.020296e-07, 3.58072e-08, -1.407835e-09),
    4: (0.0, 7.082855e-03, -3.540396e-03, 6.539935e-04, -7.404378e-05, 5.252761e-06, -2.001017e-07, 3.039063e-09),
    5: (0.0, -1.301872e-02, 2.395922e-03, -3.461682e-04, 3.123056e-05, -3.03369e-06, 2.440528e-07, -8.466106e-09),
    6: (0.0, -4.908348e-03, 1.359669e-03, -3.723532e-04, 6.254493e-05, -5.341744e-06, 2.354392e-07, -4.234854e-09),
    7: (0.0, 1.902303e-03, 6.157765e-04, -2.616993e-04, 7.076076e-05, -1.052788e-05, 8.950113e-07, -3.087408e-08),
    8: (0.0, -2.51552e-02, 2.029833e-03, 4.54044e-05, -4.086961e-04, 1.473443e-04, -2.43186e-05, 1.496527e-06),
    9: (-39.37373, -1.937128e-02, 2.740034e-03, -4.045729e-04, 2.404788e-05, 8.489116e-07, -1.907947e-07, 7.252326e-09),
}  # fmt: skip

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
