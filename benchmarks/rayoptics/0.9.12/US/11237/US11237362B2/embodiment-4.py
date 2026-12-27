"""US11237362B2/embodiment-4: wide-angle lens, 4 elements, 0.95 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 0.95 / 2.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.604, 0.25, (1.545, 56.1)),  # 1
    (2.023, 0.179, None),
    (0.0, 0.102, None),  # 3: stop
    (-3.997, 0.799, (1.544, 56)),
    (-1.127, 0.171, None),  # 5
    (0.0, -0.141, None),
    (1.132, 1.005, (1.544, 56)),
    (-0.396, 0.067, None),
    (-0.293, 0.458, (1.669, 19.4)),
    (-0.673, 0.43, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.332, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-72.036, 1.666e+00, -2.6705e+00, -3.2417e+00, 4.2689e+01, -1.0578e+02, 8.6563e+01, 0.0, 0.0, 0.0),
    2: (0.0, 3.3538e+00, 1.7269e+02, -7.2854e+03, 1.6674e+05, -2.2047e+06, 1.6813e+07, -6.6944e+07, 1.0553e+08, 0.0),
    4: (0.0, 8.941e-01, 7.9603e+00, -5.2243e+01, 9.837e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.5952e+00, 1.3025e+01, -5.7998e+01, 1.4802e+02, -1.9252e+02, 9.905e+01, 0.0, 0.0, 0.0),
    7: (-25.796, 2.7747e-01, 2.4967e+00, -2.0586e+01, 7.9577e+01, -1.8745e+02, 2.6518e+02, -2.0454e+02, 6.5779e+01, 0.0),
    8: (-3.3947, 1.8644e-01, -8.6527e+00, 6.443e+01, -2.471e+02, 5.4857e+02, -7.1202e+02, 5.023e+02, -1.4812e+02, 0.0),
    9: (-2.3994, 6.8011e-01, -9.6345e+00, 7.7312e+01, -3.3227e+02, 8.441e+02, -1.3147e+03, 1.2366e+03, -6.4368e+02, 1.4181e+02),
    10: (-0.91149, 1.2383e+00, -8.5001e-01, -4.2918e+00, 4.2061e+01, -1.5868e+02, 3.2621e+02, -3.8418e+02, 2.4303e+02, -6.3874e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9}  # number: front surface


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
