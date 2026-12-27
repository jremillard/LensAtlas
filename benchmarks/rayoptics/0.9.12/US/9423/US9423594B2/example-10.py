"""US9423594B2/example-10: miniature camera lens, 6 elements, 2.87 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.87 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.3871, 0.44, (1.53385, 53.84)),  # 1
    (-3.0362, 0.07, None),
    (0.0, 0.0, None),  # 3: stop
    (2.786, 1.02, (1.53385, 53.84)),
    (-0.8961, 0.08, None),  # 5
    (-1.256, 0.3, (1.63351, 23.63)),
    (-10.3793, 0.64, None),
    (-0.7268, 0.41, (1.63351, 23.63)),
    (-1.0129, 0.07, None),
    (5.5017, 0.54, (1.53385, 53.84)),  # 10
    (-2.5333, 0.11, None),
    (2.2907, 0.5, (1.53385, 53.84)),
    (1.0921, 0.4, None),
    (0.0, 0.15, (1.51633, 64.14)),
    (0.0, 0.52, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-0.67160065, 4.4865563e-03, 7.4736534e-04, -1.5678468e-03, -3.2440985e-03, -4.700401e-03, 2.1420618e-03, 1.8230422e-02, -6.28818e-03),
    2: (-1.91114085, -7.9320497e-04, 1.0491292e-04, 2.5410732e-03, 1.0095846e-03, -9.4824141e-02, 3.2206656e-02, 1.9815614e-01, -6.5219203e-02),
    4: (-23.326606, -2.0630285e-02, 2.5682304e-01, -5.1582192e-01, 4.2387273e-01, -1.3763327e-01, -4.8201815e-01, 6.5081204e-01, -2.271254e-01),
    5: (-0.51595169, 2.0544964e-01, -3.8867471e-02, 1.2364476e-01, -2.2689918e-01, -1.0433465e-01, 5.6211944e-02, -1.1714831e-01, 2.6684435e-01),
    6: (-4.0254314, 1.7603508e-01, -2.2101556e-01, 8.7057227e-02, -3.2423992e-01, -1.4269656e-01, 2.6038497e-01, -2.2525018e-02, 1.132509e-01),
    7: (-5.5814038, 1.2762986e-02, -8.0020991e-02, 4.3044321e-01, -9.9508734e-01, 8.6612817e-01, -2.4470301e-01, -2.6374438e-02, 5.7502349e-03),
    8: (-1.66227952, -2.4669235e-01, 1.0404499e+00, -2.7758985e+00, 4.3924467e+00, -3.5183149e+00, 1.008263e+00, 3.6071114e-01, -2.2118667e-01),
    9: (-1.59354238, -1.9274487e-01, 7.2300116e-01, -1.5726895e+00, 1.7123294e+00, -8.1848276e-01, -5.6658229e-02, 2.1309985e-01, -4.8503688e-02),
    10: (-1.26152803, 3.0264627e-02, -4.6584249e-02, -9.2634701e-03, -1.0249374e-03, 5.1312643e-04, 4.6359575e-04, -4.9657011e-05, -8.5961448e-04),
    11: (-0.47442423, 4.3931858e-02, 3.0643761e-02, -2.345954e-03, -2.4619336e-03, -1.1085884e-03, -4.0290543e-04, 7.8678406e-06, 2.1633805e-04),
    12: (-3.3204004, 8.4484051e-02, -5.3337725e-01, 4.7501379e-01, -1.3915288e-01, -4.1007469e-02, 4.2384546e-02, -1.1343275e-02, 1.0173625e-03),
    13: (-7.9619741, 1.1934148e-01, -2.3855001e-01, 1.1871491e-01, 2.9556049e-02, -6.0274196e-02, 2.757116e-02, -5.6029164e-03, 4.2791525e-04),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
