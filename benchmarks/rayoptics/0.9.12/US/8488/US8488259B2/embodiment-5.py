"""US8488259B2/embodiment-5: miniature camera lens, 5 elements, 4.28 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.28 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.209, None),  # 1: stop
    (1.54888, 0.737, (1.544, 55.9)),
    (-55.5556, -0.018, None),
    (0.0, 0.116, None),
    (-23.8958, 0.26, (1.634, 23.8)),  # 5
    (4.0821, 0.164, None),
    (0.0, 0.299, None),
    (-7.0863, 0.405, (1.634, 23.8)),
    (-11.539, -0.204, None),
    (0.0, 0.41, None),  # 10
    (-2.16433, 0.695, (1.544, 55.9)),
    (-0.7705, -0.585, None),
    (0.0, 0.821, None),
    (-3.2807, 0.35, (1.535, 56.3)),
    (1.42585, 0.855, None),  # 15
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.527, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.27378, 2.03368e-01, -1.81867e-01, 1.8769e-01, -1.89591e-01, 1.23558e-01, -6.30006e-02),
    3: (-50.0, -4.2889e-02, 7.27402e-03, -1.33616e-01, -3.57697e-02, 2.80516e-01, -1.84114e-01),
    5: (-20.0, 1.16103e-02, 2.45577e-02, -3.90666e-02, -4.0182e-01, 8.68558e-01, -4.54092e-01),
    6: (-0.656159, 6.00484e-02, 1.06047e-02, 1.02386e-01, -3.76706e-01, 4.68421e-01, -1.41967e-01),
    8: (-4.64443, -1.34227e-01, -1.61895e-01, 2.45441e-01, -2.54399e-01, 5.03023e-02, 0.0),
    9: (-0.539004, -9.89189e-02, -7.02371e-02, 9.61757e-02, -4.95296e-02, 1.76912e-02, 0.0),
    11: (1.38391, -5.76502e-02, 1.59198e-01, -1.65792e-01, 1.86402e-01, -9.96821e-02, 1.97243e-02),
    12: (-3.14329, -1.59077e-01, 1.5694e-01, -8.43189e-02, 4.14531e-02, -1.09912e-02, 7.70059e-04),
    14: (-46.623, -3.97001e-03, -2.56104e-02, 9.43227e-03, -4.04448e-04, -1.85825e-04, 1.77145e-05),
    15: (-13.26, -5.99998e-02, 1.45555e-02, -4.32403e-03, 9.74873e-04, -1.43984e-04, 1.01375e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 8, 4: 11, 5: 14}  # number: front surface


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
