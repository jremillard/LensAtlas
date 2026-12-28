"""US10877245B2/example-1: camera lens, 4 elements, 10.689 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 10.689 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.254501135, 1.134841384, (1.5441, 56.11)),  # 1: stop
    (-152.590894, 0.030001661, None),
    (4.820975086, 0.900080445, (1.6349, 23.97)),
    (2.048937542, 0.960625226, None),
    (-2.46741293, 0.817889534, (1.6144, 25.95)),  # 5
    (-3.11220229, 0.030892447, None),
    (3.323254281, 0.700000126, (1.5441, 56.11)),
    (5.614984106, 0.967508944, None),
    (0.0, 0.11, (1.5167, 64.17)),
    (0.0, 5.72105725, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.12247811, -2.93087621e-03, -6.03090776e-04, -9.43451358e-05, 1.54995264e-05, -8.14345763e-06, 0.0),
    2: (0.0, 3.08885231e-03, -1.55177834e-03, 1.35090893e-03, -4.95921618e-04, 6.88446582e-05, 0.0),
    3: (0.0, -9.71881812e-03, -7.75346961e-04, 1.46983797e-03, -5.84288723e-04, 7.69230485e-05, 0.0),
    4: (0.0, -1.67492903e-02, 1.12149397e-03, -2.38906969e-04, 7.49703655e-04, -2.0101295e-04, 0.0),
    5: (0.0, 4.27481176e-02, -1.87912212e-02, 9.0278655e-03, -1.54167364e-03, 7.24405414e-07, 1.22461623e-05),
    6: (0.0, 4.14217107e-03, -2.67943122e-03, 2.3875287e-03, -5.79265734e-04, 2.64231849e-06, 9.64415333e-06),
    7: (0.0, -3.44593845e-02, 6.49482597e-03, -5.91158915e-04, 2.84559575e-05, -5.93158735e-05, 0.0),
    8: (0.0, -1.23689361e-02, -6.92154503e-04, 7.76013714e-04, -5.04688822e-05, -5.27842068e-05, 0.0),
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
print(json.dumps(out))
