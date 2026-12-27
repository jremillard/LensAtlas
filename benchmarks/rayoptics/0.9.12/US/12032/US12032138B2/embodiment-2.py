"""US12032138B2/embodiment-2: miniature camera lens, 5 elements, 1.684 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.684 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-3.97937667, 0.283, (1.671, 19.23)),  # 1
    (-2.766100658, 0.403, None),
    (0.0, 0.042, None),  # 3: stop
    (150.0, 0.47, (1.535, 55.69)),
    (-1.320256086, 0.105, None),  # 5
    (-1.763158783, 0.233, (1.671, 19.23)),
    (-4.88257828, 0.146, None),
    (-1.060344276, 0.638, (1.535, 55.69)),
    (-0.399705416, 0.025, None),
    (1.514808839, 0.299, (1.635, 23.96)),  # 10
    (0.476405413, 0.411, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.548, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-147.0777, 3.699569e-03, 3.245019e-01, -1.003466e+00, 1.860093e+00, -2.251013e+00, 1.782496e+00, -8.803621e-01, 2.44335e-01, -2.89823e-02),
    2: (-36.32542, 1.687659e-01, -3.789573e-01, 8.299876e-01, -1.264922e+00, 1.165597e+00, -4.299424e-01, -1.671518e-01, 1.980069e-01, -4.854151e-02),
    4: (-2000.0, -1.031791e+00, 3.327667e+01, -6.386845e+02, 5.200207e+03, 1.085601e+04, -5.825026e+05, 4.828334e+06, -1.762832e+07, 2.478881e+07),
    5: (-10.06771, -2.710119e+00, 3.080427e+01, -3.876034e+02, 2.776574e+03, -1.134702e+04, 2.530955e+04, -2.690087e+04, 8.252187e+03, 0.0),
    6: (5.888426, -1.954072e+00, -7.127676e+00, 3.916744e+02, -5.956888e+03, 4.533356e+04, -1.945592e+05, 4.796585e+05, -6.342984e+05, 3.491022e+05),
    7: (-37.47356, -2.060609e+00, 1.737426e+01, -6.889238e+01, 5.792732e+00, 7.509005e+02, -2.460669e+03, 3.670281e+03, -2.721441e+03, 8.146193e+02),
    8: (-7.595179, -1.732212e+00, 1.316862e+01, -2.754234e+00, -2.803493e+02, 1.238657e+03, -2.548177e+03, 2.86505e+03, -1.707251e+03, 4.238514e+02),
    9: (-4.186605, -2.398094e+00, 1.521252e+01, -7.367453e+01, 2.546801e+02, -5.757976e+02, 8.157391e+02, -6.926264e+02, 3.213721e+02, -6.261223e+01),
    10: (-2.571593, 1.000524e-01, -5.059211e-01, 7.922488e-01, -1.063512e+00, 1.004279e+00, -5.957268e-01, 2.134818e-01, -4.260135e-02, 3.651073e-03),
    11: (-5.798978, 6.022806e-02, -1.955728e-01, 1.572461e-01, -1.125854e-01, 8.564636e-02, -4.954112e-02, 1.746708e-02, -3.301626e-03, 2.564064e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
