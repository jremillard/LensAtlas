"""US8917458B2/embodiment-8: miniature camera lens, 5 elements, 2.9 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.9 / 2.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.033, None),  # 1: stop
    (1.95229, 0.473, (1.544, 55.9)),
    (-13.8055, 0.257, None),
    (-10.9132, 0.275, (1.64, 23.3)),
    (3.4703, 0.157, None),  # 5
    (-90.9091, 0.59, (1.544, 55.9)),
    (-15.1667, 0.242, None),
    (3.3014, 0.399, (1.544, 55.9)),
    (-1.14089, 0.243, None),
    (10.7185, 0.364, (1.544, 55.9)),  # 10
    (0.82182, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.302, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-11.9689, 1.68698e-01, -3.62662e-01, 5.27735e-01, -1.01535e+00, -9.42319e-02, -1.65949e-02),
    3: (-1.0, -1.54213e-01, -2.9706e-01, 2.46864e-01, -7.04759e-01, -5.79924e-03, -6.6585e-02),
    4: (-1.0, -3.72191e-01, -1.54595e-01, -2.69726e-01, -3.72009e-01, 8.66233e-01, -2.28404e-01),
    5: (-22.9578, -1.3277e-01, -1.18651e-01, 2.40063e-01, -4.39629e-01, 3.9619e-01, -1.23711e-01),
    6: (-20.0, -1.04936e-01, -9.88618e-02, 2.57453e-01, -3.59476e-01, 2.63216e-01, -4.74738e-02),
    7: (3.0, -3.87786e-01, -2.49915e-02, 1.51722e-01, -6.93776e-02, 3.69063e-02, 2.43085e-03),
    8: (-16.2772, -8.39686e-02, 4.33424e-02, -2.17465e-01, 3.07454e-01, -1.68398e-01, 3.18081e-02),
    9: (-5.78105, 8.96819e-02, 1.10405e-01, -1.37331e-01, 6.25123e-02, -1.70933e-02, 2.72283e-03),
    10: (-1.0, -1.74388e-01, 6.28978e-02, 2.77485e-02, -1.75951e-02, -4.00917e-03, 2.17286e-03),
    11: (-4.40079, -1.32496e-01, 5.8388e-02, -1.72388e-02, 3.24052e-03, -5.96251e-04, 5.58231e-05),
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
