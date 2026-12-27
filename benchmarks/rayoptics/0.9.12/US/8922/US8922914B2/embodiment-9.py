"""US8922914B2/embodiment-9: miniature camera lens, 4 elements, 2.26 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.26 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (1.215, 0.447, (1.544, 55.9)),
    (22.55, 0.199, None),
    (-5.396, 0.265, (1.65, 21.4)),
    (2.695, 0.156, None),  # 5
    (-14.203, 0.72, (1.514, 56.8)),
    (-0.418, 0.05, None),
    (-8.685, 0.3, (1.535, 55.7)),
    (0.514, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.263, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.17682, -4.364e-02, 2.0635e-02, -8.0816e-01, -1.8419e+00, 1.3761e+01, -4.5945e+01, 0.0),
    3: (-55.095, -4.0836e-01, -1.3413e-02, -6.7669e+00, 2.6031e+01, -6.7077e+01, 5.6057e+01, 0.0),
    4: (75.69, -1.0727e+00, -1.9872e-01, -1.6579e+00, -8.2797e+00, 2.7189e+01, 0.0, 0.0),
    5: (-68.696, -3.7065e-01, -2.7882e-01, -4.4323e-01, 2.8455e+00, -3.474e+00, 0.0, 0.0),
    6: (88.36, -2.7825e-01, 2.0243e-01, -2.8063e-01, -8.2136e+00, 2.634e+01, -2.9199e+01, 6.5501e+00),
    7: (-3.2888, -6.9629e-01, 1.1981e+00, -2.0295e+00, 1.3479e+00, 1.2208e+00, -3.0769e+00, 2.2628e+00),
    8: (-1.0, -1.112e-01, -5.2461e-01, 1.6958e+00, -3.2922e+00, 3.9537e+00, -2.7262e+00, 8.1259e-01),
    9: (-6.8555, -3.618e-01, 5.1991e-01, -7.3732e-01, 6.9143e-01, -4.0778e-01, 1.3297e-01, -1.7651e-02),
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
