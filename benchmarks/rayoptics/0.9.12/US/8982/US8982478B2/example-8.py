"""US8982478B2/example-8: miniature camera lens, 5 elements, 4.07 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.07 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.169, None),  # 1: stop
    (1.6808, 0.69, (1.54488, 54.87)),
    (-23.9719, 0.166, None),
    (-2.7566, 0.304, (1.63351, 23.63)),
    (-18.9949, 0.281, None),  # 5
    (6.76, 0.348, (1.53391, 55.89)),
    (-37.9996, 0.498, None),
    (-2.7367, 0.33, (1.63351, 23.63)),
    (-8.1929, 0.122, None),
    (1.081, 0.504, (1.53391, 55.89)),  # 10
    (1.1623, 0.543, None),
    (0.0, 0.3, (1.567, 37.8)),
    (0.0, 0.745, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-23.8823, -8.01029e-03, 7.57935e-01, -7.90998e-01, 1.42293e+00, -1.58208e+01, 6.17285e+01, -1.18007e+02, 1.19231e+02, -5.34045e+01, 2.61311e+00, -1.27117e+01, 3.07617e+01, -1.98955e+01, 4.27014e+00),
    3: (-635.999, -1.10075e-02, 9.73856e-04, 3.29062e-01, -1.94354e+00, 4.09745e+00, -3.47166e+00, 1.37904e+00, -5.38352e+00, 1.11153e+01, -6.52067e+00, -2.18017e+00, 2.82339e+00, 2.61814e-01, -5.78042e-01),
    4: (-48.1536, -2.9063e-02, -7.37298e-02, -1.16428e-01, 1.87178e+00, -7.48925e+00, 1.43798e+01, -1.05027e+01, -3.04661e+00, -6.52249e-01, 2.31183e+01, -2.77483e+01, 9.74433e+00, 1.96542e+00, -1.47749e+00),
    5: (-6953.35, 5.24943e-02, -2.0843e-01, 5.95955e-01, -8.71975e-01, 5.46055e-01, 5.23808e-01, -1.03741e+00, 7.40814e-01, -1.86751e+00, 3.06012e+00, -1.61821e+00, -2.95685e-01, 6.86014e-01, -2.85455e-01),
    6: (-108.423, -1.20776e-01, 9.05217e-01, -2.64133e+00, 3.75149e+00, -3.2593e+00, 1.53869e+00, -1.49028e+00, 4.97605e+00, -5.92196e+00, -8.30138e-02, 4.81352e+00, -3.49529e+00, 1.12761e+00, -2.07267e-01),
    7: (-8.31852, 4.56293e-02, -1.28292e-01, 8.27454e-01, -1.99453e+00, 1.08497e+00, 6.8082e-01, 6.06619e-01, -2.48492e+00, 1.00019e+00, 7.4998e-01, -4.23488e-01, 7.44654e-02, -1.94754e-01, 1.07574e-01),
    8: (-79.3655, -1.58174e-01, 7.08341e-01, -1.07014e+00, 1.18865e+00, -6.93158e-01, -8.99894e-01, 8.95643e-01, 1.01138e+00, -1.16583e+00, -3.36032e-01, 6.9303e-01, -1.66741e-01, -4.64114e-02, 1.8186e-02),
    9: (-22.2973, -5.93602e-02, -4.49042e-01, 1.66858e+00, 2.20211e-01, -7.70013e+00, 1.44665e+01, -1.40307e+01, 9.87599e+00, -8.98562e+00, 1.06707e+01, -9.53725e+00, 5.18912e+00, -1.53797e+00, 1.90732e-01),
    10: (-34.1667, 5.89656e-01, -7.85678e-01, -1.53695e-01, 8.77863e-01, -5.54372e-01, -1.93578e-01, 3.50532e-01, -1.14059e-01, 1.96828e-02, -2.05453e-02, 6.18022e-03, 2.35005e-03, -1.17047e-03, 1.08486e-04),
    11: (-4.45144, 2.52201e-01, -1.39328e+00, 3.47571e+00, -5.43169e+00, 5.00596e+00, -2.42304e+00, 3.07293e-01, 1.4317e-01, 8.79521e-02, -1.39559e-01, 5.22151e-02, -4.83527e-03, -1.24939e-03, 2.34473e-04),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
