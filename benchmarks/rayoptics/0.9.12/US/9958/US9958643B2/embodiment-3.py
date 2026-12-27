"""US9958643B2/embodiment-3: miniature camera lens, 4 elements, 1.331 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.331 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.83935305, 0.175, (1.584, 29.88)),  # 1
    (0.779262354, 0.085, None),
    (0.0, 0.05, None),  # 3: stop
    (0.623234619, 0.285, (1.545, 55.96)),
    (-11.00170615, 0.123, None),  # 5
    (-0.364938387, 0.175, (1.642, 22.46)),
    (-0.410676892, 0.05, None),
    (1.0692297, 0.175, (1.642, 22.46)),
    (0.820249597, 0.138, None),
    (0.0, 0.21, (1.517, 64.13)),  # 10
    (0.0, 0.442, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-15.5967, 2.960488e+00, -8.781953e+01, 2.168917e+03, -3.808808e+04, 4.172494e+05, -2.731712e+06, 9.752197e+06, -1.459442e+07, 1.874089e+01),
    2: (-32.85895, 5.065976e+00, -1.155499e+02, 1.873961e+02, 4.119672e+04, -9.858251e+05, 1.068435e+07, -5.730864e+07, 1.229646e+08, 0.0),
    4: (-0.3283737, -7.17666e-01, -5.059534e+01, 2.209574e+03, -6.23921e+04, 9.875788e+05, -9.081709e+06, 4.401602e+07, -8.582584e+07, 0.0),
    5: (-27.15604, 3.614461e-01, -7.045897e+01, 1.490315e+03, -2.783463e+04, 2.549608e+05, -1.110874e+06, 2.625091e+06, -4.104192e+06, 0.0),
    6: (-1.097425, 2.214305e+00, -8.731178e+01, 2.841182e+03, -5.162307e+04, 5.492447e+05, -3.05491e+06, 7.919499e+06, -6.82218e+06, 0.0),
    7: (-1.384866, -4.78089e+00, 1.414294e+02, -1.711255e+03, 9.272611e+03, 4.055356e+04, -7.07376e+05, 2.99254e+06, -4.349295e+06, 0.0),
    8: (-90.0, -5.43865e+00, 9.066051e+01, -1.364068e+03, 1.266697e+04, -7.011162e+04, 2.041429e+05, -2.001005e+05, -1.771508e+05, 0.0),
    9: (-10.42971, -5.344102e+00, 5.295146e+01, -4.481013e+02, 2.489477e+03, -8.594433e+03, 1.680325e+04, -1.520673e+04, 2.609779e+03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
