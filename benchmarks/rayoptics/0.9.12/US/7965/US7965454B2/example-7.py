"""US7965454B2/example-7: miniature camera lens, 5 elements, 5.673 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.673 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.117, 0.83, (1.5447, 56.2)),  # 1
    (-10.718, 0.02, None),
    (0.0, 0.065, None),  # 3: stop
    (6.584, 0.326, (1.632, 23.4)),
    (2.041, 0.625, None),  # 5
    (-4.849, 0.555, (1.5447, 56.2)),
    (-3.134, 0.628, None),
    (-2.531, 0.907, (1.5447, 56.2)),
    (-1.488, 0.764, None),
    (-6.064, 0.45, (1.5447, 56.2)),  # 10
    (2.87, 0.829, None),
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 0.15774, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.15774, 1.2623e-03, 1.5096e-03, -1.2604e-03, -7.892e-04, 2.3414e-03, -1.1426e-03),
    2: (-3.9157, 4.6401e-02, -2.6258e-02, -1.2016e-02, 5.7931e-02, -6.0714e-02, 2.0234e-02),
    4: (-30.0, -1.6032e-03, 5.9117e-03, 1.3271e-03, -1.9584e-02, 2.6067e-02, -1.4915e-02),
    5: (-3.4811, -8.1243e-03, 3.9713e-02, 7.6648e-03, -6.252e-02, 7.8022e-02, -3.342e-02),
    6: (15.153, -2.3998e-02, 2.5203e-02, -3.1287e-02, 5.4715e-02, -3.3934e-02, 1.1349e-02),
    7: (3.596, -3.8212e-03, 1.0828e-02, -4.5987e-03, 8.2107e-03, -3.2772e-03, 9.6076e-04),
    8: (-6.901, -5.2359e-02, 9.0282e-03, 9.5207e-04, -1.3095e-03, 9.0252e-04, -1.6162e-04),
    9: (-3.4824, -5.5914e-02, 1.8374e-02, -5.9403e-03, 1.0535e-03, 1.6468e-04, -4.1647e-05),
    10: (-7.0177, -2.5267e-02, 1.3295e-03, 8.7644e-04, -1.6695e-04, 1.3419e-05, -4.4088e-07),
    11: (-14.952, -3.1634e-02, 5.3687e-03, -1.0529e-03, 1.431e-04, -1.1165e-05, 3.8192e-07),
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
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
