"""US8369027B2/embodiment-5: miniature camera lens, 5 elements, 3.22 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.22 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.108, None),  # 1: stop
    (1.35974, 0.469, (1.535, 56.3)),
    (-94.5805, 0.052, None),
    (64.9301, 0.25, (1.634, 23.8)),
    (4.9995, 0.42, None),  # 5
    (-2.8386, 0.251, (1.634, 23.8)),
    (-95.5224, 0.078, None),
    (-5.939, 0.758, (1.544, 55.9)),
    (-0.59311, 0.189, None),
    (-2.38701, 0.283, (1.544, 55.9)),  # 10
    (0.90016, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.454, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.0842, 2.92689e-01, -4.37362e-01, 2.94062e-01, -1.84393e-01, -8.9329e-01, 1.03635e+00, 0.0),
    3: (37.125, -4.51557e-01, 1.34542e+00, -2.64066e+00, 2.7533e+00, -1.91786e+00, 1.49388e+00, -5.47096e-03),
    4: (95.9063, -3.84043e-01, 2.05106e+00, -4.05797e+00, 4.27879e+00, 1.34808e+00, -4.51671e+00, 6.65262e-08),
    5: (40.7822, -2.09728e-02, 2.85486e-02, 1.57366e+00, -3.7866e+00, 3.44998e+00, -1.14527e+00, 5.16376e-08),
    6: (12.5837, -2.51313e-01, -5.70087e-01, 3.88055e-01, 2.46156e+00, -1.89729e+00, -6.67712e-03, 5.9385e-08),
    7: (-48.4375, -4.32233e-01, 3.71025e-01, -6.02643e-01, 1.0154e+00, -5.13526e-01, -1.16024e-02, 0.0),
    8: (-11.6488, -4.76871e-01, 1.02873e+00, -1.22237e+00, 1.08665e+00, -6.85338e-01, 2.46794e-01, -5.2032e-02),
    9: (-2.91635, -3.78268e-01, 4.78088e-01, -4.12211e-01, 4.18492e-01, -2.21587e-01, 2.91292e-02, 4.15633e-03),
    10: (0.0, 1.66625e-02, 9.83717e-03, 3.31263e-02, -4.61935e-02, 2.93474e-02, -9.7954e-03, 1.34119e-03),
    11: (-8.95189, -1.70531e-01, 1.32212e-01, -7.28294e-02, 2.61277e-02, -5.48836e-03, 4.87703e-04, 0.0),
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
