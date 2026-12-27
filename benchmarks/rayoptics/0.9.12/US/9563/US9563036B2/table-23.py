"""US9563036B2/table-23: miniature camera lens, 4 elements, 2.602 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 600.0
STOP = 1
EPD = 2.602 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.71292, 0.38171, (1.5441, 56.06368)),  # 1: stop
    (-82.93521, 0.06127, None),
    (0.0, 0.32214, None),
    (-2.99453, 0.55905, (1.5441, 56.06368)),
    (-1.2841, 0.18224, None),  # 5
    (-0.49647, 0.34177, (1.6425, 22.45544)),
    (-0.88152, 0.03097, None),
    (1.05292, 0.87625, (1.5346, 56.04928)),
    (1.39616, 0.40577, None),
    (0.0, 0.21, (1.5168, 64.13477)),  # 10
    (0.0, 0.51339, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.809736, 3.11337e-04, -4.23221e-01, 1.99682e+00, -8.98568e+00, 2.55814e+01, -4.56047e+01, 3.35356e+01),
    2: (99.0, -1.47267e-01, 2.05335e-01, -2.29326e+00, 6.67714e+00, -1.26431e+01, 1.2524e+01, -4.95913e+00),
    4: (13.8546, -2.45721e-01, 1.11283e+00, -7.97159e+00, 2.67059e+01, -4.895e+01, 4.32986e+01, -1.11707e+01),
    5: (-4.78421, -2.55177e-01, -1.35694e+00, 5.61291e+00, -1.27982e+01, 1.83626e+01, -1.54412e+01, 5.47973e+00),
    6: (-3.91527, -1.04737e+00, 1.91291e+00, -1.03818e+00, 8.28666e-02, -7.2063e-01, 8.84894e-01, -3.65905e-01),
    7: (-1.53405, -8.42553e-02, 1.14144e-01, 4.85341e-01, -5.78511e-01, 1.37111e-01, 8.58529e-02, -3.73888e-02),
    8: (-11.964, -3.47164e-02, -1.11575e-01, 1.5589e-01, -1.02888e-01, 3.67156e-02, -6.0956e-03, 1.9281e-04),
    9: (-5.3086, -5.45854e-02, -3.54359e-03, 1.43811e-02, -8.50527e-03, 2.28063e-03, -2.76813e-04, 9.06057e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
