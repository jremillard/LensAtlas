"""US12181730B2/embodiment-6: telephoto lens, 5 elements, 11.91 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 11.91 / 2.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.1727, 1.658, (1.545, 56.1)),  # 1
    (-5.0507, 0.061, None),
    (-13.9574, 0.599, (1.566, 37.4)),
    (2.2864, 0.54, None),
    (0.0, -0.019, None),  # 5: stop
    (26.7816, 0.717, (1.534, 56)),
    (-5.8499, 1.83, None),
    (11.5215, 0.371, (1.686, 18.4)),
    (11.388, 0.091, None),
    (0.0, -0.061, None),  # 10
    (1.7893, 0.334, (1.587, 28.3)),
    (1.6088, 1.68, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 4.485, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.282964, -1.24762e-03, -1.07747e-05, 2.73037e-05, -1.4782e-05, 0.0, 0.0, 0.0),
    2: (0.0, 1.05959e-02, 3.18904e-04, -4.96513e-04, 6.1794e-05, -2.07453e-06, 0.0, 0.0),
    3: (21.9778, -3.40465e-02, 1.21132e-02, -2.31822e-03, 2.96249e-04, -2.57401e-05, 1.2461e-06, 0.0),
    4: (-0.709377, -3.89721e-02, 4.23708e-03, -1.38304e-03, 6.30298e-04, -9.86577e-05, 3.53038e-06, 0.0),
    6: (0.0, 3.36137e-02, -7.98139e-03, -1.08397e-03, 4.40145e-04, 3.46861e-05, -1.00945e-05, 0.0),
    7: (-1.96229, 1.63811e-02, 2.72507e-04, -1.10061e-03, -1.0172e-04, 1.16701e-04, -1.12494e-05, 0.0),
    8: (-17.7868, 3.5638e-02, -3.4793e-02, 1.93941e-02, -9.85966e-03, 2.47565e-03, -1.20691e-04, -3.2604e-05),
    9: (37.4083, -6.72356e-03, -1.43087e-02, 1.49777e-02, -1.30727e-02, 5.44822e-03, -1.02344e-03, 6.28661e-05),
    11: (-0.209922, -1.25097e-01, 1.18355e-02, 1.58508e-02, -1.09936e-02, 2.82514e-03, -2.24189e-04, -2.0444e-05),
    12: (-1.01112, -8.04085e-02, -4.9546e-03, 2.82013e-02, -1.63713e-02, 4.28259e-03, -4.50455e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11}  # number: front surface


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
