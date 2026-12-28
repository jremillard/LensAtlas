"""US12366728B2/embodiment-3: wide-angle lens, 5 elements, 1.255 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 1000.0
STOP = 5
EPD = 1.255 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.098, 0.35, (1.536, 54.958)),  # 1
    (0.729, 0.338, None),
    (0.995, 0.569, (1.661, 20.37)),
    (1.643, 0.231, None),
    (0.0, 0.016, None),  # 5: stop
    (3.043, 0.844, (1.535, 55.74)),
    (-0.9, 0.05, None),
    (-2.173, 0.348, (1.661, 20.4)),
    (13.171, 0.388, None),
    (0.794, 0.796, (1.537, 54.3)),  # 10
    (1.695, 0.323, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.385, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (19.01, 1.504e-01, -2.572e-01, 2.756e-01, -1.881e-01, 8.579e-02, -2.606e-02, 5.049e-03, -5.609e-04, 2.684e-05),
    2: (-1.284, 2.757e-01, 7.254e-01, -1.19e+01, 5.319e+01, -1.408e+02, 2.481e+02, -2.816e+02, 1.847e+02, -5.272e+01),
    3: (0.06347, -5.91e-02, 6.562e-01, -1.229e+01, 8.455e+01, -3.196e+02, 7.428e+02, -1.056e+03, 8.477e+02, -2.966e+02),
    4: (5.912, -2.462e-01, 1.667e+01, -3.256e+02, 3.974e+03, -3.028e+04, 1.453e+05, -4.264e+05, 6.989e+05, -4.91e+05),
    6: (0.7007, 3.396e-01, -1.55e+01, 3.986e+02, -6.023e+03, 5.539e+04, -3.157e+05, 1.085e+06, -2.046e+06, 1.613e+06),
    7: (0.2152, -4.204e-01, 1.866e+00, 2.95e+01, -4.581e+02, 2.673e+03, -8.563e+03, 1.593e+04, -1.619e+04, 6.975e+03),
    8: (-4.115, -1.402e+00, 1.118e+01, -6.308e+01, 2.102e+02, -4.914e+02, 8.965e+02, -1.319e+03, 1.345e+03, -6.351e+02),
    9: (71.85, -1.516e+00, 7.689e+00, -3.323e+01, 1.075e+02, -2.443e+02, 3.7e+02, -3.516e+02, 1.889e+02, -4.358e+01),
    10: (-4.278, -1.589e-01, 2.061e-01, -3.011e-01, 3.911e-01, -4.025e-01, 2.836e-01, -1.255e-01, 3.082e-02, -3.151e-03),
    11: (-8.525, -1.76e-01, 2.251e-01, -2.583e-01, 2.06e-01, -1.028e-01, 2.841e-02, -3.25e-03, -1.681e-04, 5.382e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
