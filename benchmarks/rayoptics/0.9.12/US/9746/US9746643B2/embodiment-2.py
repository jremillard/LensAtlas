"""US9746643B2/embodiment-2: miniature camera lens, 5 elements, 4.833 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.833 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.034, None),  # 1: stop
    (3.433247182, 0.55, (1.565, 58)),
    (5.19625766, 0.576, None),
    (-1.512665852, 0.327, (1.65, 21.4)),
    (-1.605018141, 0.05, None),  # 5
    (2.361695079, 0.492, (1.583, 30.2)),
    (1.454093279, 0.136, None),
    (2.150390914, 2.745, (1.565, 58)),
    (-2.733412015, 0.608, None),
    (-4.265146638, 0.559, (1.607, 26.6)),  # 10
    (4.214297713, 0.4, None),
    (0.0, 0.2, (1.517, 64.13)),
    (0.0, 0.869, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-8.629475, 9.461341e-03, -4.780743e-03, -1.439673e-03, 5.377027e-04, -4.341801e-05, -9.547468e-06),
    3: (-5.005119, -3.122262e-02, 1.76501e-04, -2.402534e-03, 1.95785e-04, 4.286351e-04, -1.010978e-04),
    4: (-1.476027, 3.750494e-02, 1.17684e-02, -8.313273e-03, 8.188345e-04, 3.943149e-04, -9.184088e-05),
    5: (-3.647437, 1.558045e-02, 1.627703e-02, -4.55736e-03, -5.648085e-04, 2.716994e-04, -2.225498e-05),
    6: (-9.827019, 2.352323e-02, -6.67909e-03, 2.782409e-04, 1.717272e-04, -6.625468e-05, 6.271686e-06),
    7: (-5.677896, -3.050577e-03, 3.961915e-03, -1.413547e-03, -9.044427e-05, 4.001175e-05, -2.254974e-06),
    8: (-4.408132, 3.536567e-03, 1.877852e-03, -4.159789e-05, -1.481684e-04, 2.979371e-05, -1.619843e-06),
    9: (0.1624895, 3.209521e-02, -4.385547e-03, 9.147872e-04, 7.376192e-05, -3.382297e-06, -1.73086e-06),
    10: (0.5298814, -1.42126e-02, -2.113269e-03, 1.633603e-04, 1.193678e-04, -2.14752e-05, 3.841447e-07),
    11: (-14.47627, -1.450157e-02, 1.618741e-03, -5.561153e-05, -6.4702e-06, 1.160055e-06, -5.583501e-08),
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
