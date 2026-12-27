"""US12287458B2/embodiment-5: camera lens, 5 elements, 31.04 mm, f/3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 31.04 / 3.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.265, 2.218, (1.581, 40.9)),  # 1
    (33.86, 0.776, None),
    (-45.512, 1.351, (1.71, 16)),
    (10.438, 0.686, None),
    (0.0, -0.157, None),  # 5: stop
    (61.961, 1.8, (1.669, 19.5)),
    (-10.51, 0.432, None),
    (7.724, 1.699, (1.66, 20.4)),
    (5.652, 0.951, None),
    (4.728, 0.75, (1.534, 56)),  # 10
    (4.641, 10.0, None),
    (0.0, 0.56, (1.517, 64.2)),
    (0.0, 10.213, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.21964, 1.6314e-05, -4.82e-06, -4.3278e-08, -6.7081e-09, -1.9842e-10, 1.4426e-12, 0.0),
    2: (21.005, -3.3548e-05, -2.4007e-07, 1.7001e-07, -6.0413e-08, 1.203e-09, 2.6136e-12, 0.0),
    3: (9.2273, -2.0618e-03, 2.4066e-04, -1.6711e-05, 7.25e-07, -1.7989e-08, 1.9551e-10, 0.0),
    4: (-2.4186, -3.6449e-03, 5.1488e-04, -4.3937e-05, 2.1899e-06, -5.6347e-08, 5.6462e-10, 0.0),
    6: (32.613, -4.5222e-05, 2.225e-04, -2.4224e-05, 1.2207e-06, -2.2822e-08, -1.0615e-10, 6.0281e-12),
    7: (-24.604, 1.6111e-04, 5.325e-06, -3.5172e-06, 5.2719e-07, -3.5473e-08, 1.2873e-09, -1.9048e-11),
    8: (-3.0373, 1.0567e-03, -1.498e-04, 1.7747e-05, -1.1147e-06, 3.8455e-08, -6.4037e-10, 2.0037e-12),
    9: (-9.6308, 2.4566e-03, -1.8032e-04, 2.5016e-05, -2.1225e-06, 1.0966e-07, -3.0137e-09, 2.4311e-11),
    10: (-5.5541, -5.958e-05, -2.0999e-04, 2.11e-05, -1.6721e-06, 9.0821e-08, -2.9994e-09, 3.7088e-11),
    11: (-2.3395, -2.1784e-03, 1.3461e-05, -1.4267e-06, 1.4847e-07, -6.6123e-09, -1.3762e-10, 9.9409e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
