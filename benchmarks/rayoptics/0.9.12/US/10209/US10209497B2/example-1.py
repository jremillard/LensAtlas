"""US10209497B2/example-1: wide-angle lens, 9 elements, 2.35 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 2.35 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.98318, 1.014, (1.79999, 30.26)),  # 1
    (3.43522, 0.901, None),
    (22.50394, 0.563, (1.53112, 55.3)),
    (3.6822, 2.676, None),
    (-12.22962, 0.887, (1.59282, 68.62)),  # 5
    (4.1539, 0.199, None),
    (4.87574, 2.253, (1.883, 40.76)),
    (-10.36724, 2.454, None),
    (0.0, 0.225, None),  # 9: stop
    (6.9263, 1.255, (1.53112, 55.3)),  # 10
    (-3.01068, 0.225, None),
    (-6.22711, 0.563, (1.804, 35.5)),
    (3.88656, 1.837, (1.497, 81.54)),
    (-6.46816, 0.225, None),
    (12.75669, 2.075, (1.497, 81.54)),  # 15
    (-3.74073, 0.225, None),
    (-6.05338, 0.563, (1.6336, 23.61)),
    (-41.12208, 3.024, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, 0.0, 5.9676977e-02, -1.8990572e-02, -3.2780212e-03, 2.4889927e-03, 1.4716371e-04, -2.0522287e-04, -5.1083795e-06, 1.1666699e-05, -1.1875211e-06),
    4: (-5.1390485, 2.9764722e-03, 6.2876551e-02, 7.0540585e-03, -2.1279975e-02, 3.3207437e-03, 4.2352014e-03, -1.5472241e-03, -1.6806023e-04, 1.288398e-04, -1.3417545e-05),
    10: (0.0, 0.0, -1.872141e-03, -1.8046466e-02, 1.4733917e-02, 3.6186878e-03, -1.1788037e-02, 1.1521912e-03, 2.0906485e-03, 9.3063825e-04, -8.6667852e-04),
    11: (0.0, 4.510094e-17, 6.0813774e-03, -5.727676e-04, -1.6174021e-02, 1.6974606e-02, 1.7954571e-03, -1.2330821e-02, 5.0358084e-03, 7.5023543e-04, -5.9413845e-04),
    17: (0.0, 0.0, 1.2353737e-02, -2.8042453e-03, -5.1293407e-03, 1.1812411e-03, 5.5506533e-04, -3.4767942e-04, 2.9282318e-05, 2.9839912e-05, -7.311524e-06),
    18: (0.0, 6.8531722e-19, 1.8111073e-02, -2.2225228e-03, -4.5996703e-03, 3.6467851e-04, 4.0014983e-04, -8.1268901e-06, -1.6398236e-05, -2.3621856e-06, 6.8570032e-07),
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
print(json.dumps(out))
