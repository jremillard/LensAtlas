"""US9575289B2/example-3: miniature camera lens, 5 elements, 3.936 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.936 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.5988, 0.732, (1.544, 55.9)),  # 1
    (-15.7333, -0.019, None),
    (0.0, 0.072, None),  # 3: stop
    (-11.9013, 0.153, (1.634, 23.8)),
    (4.87313, 0.728, None),  # 5
    (29.71108, 0.267, (1.634, 23.8)),
    (15.56135, 0.386, None),
    (-4.01211, 0.777, (1.544, 55.9)),
    (-1.01578, 0.242, None),
    (-4.15704, 0.639, (1.535, 56.3)),  # 10
    (1.40391, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.206, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.381617, 1.4122919e-01, -7.4477192e-02, 5.4590515e-02, -2.7885171e-02, 2.4476074e-03, -5.0061287e-03),
    2: (-441.5828, -1.712768e-02, 1.4123872e-02, -4.9259127e-02, 7.1883772e-02, -6.815181e-02, 1.9602446e-02),
    4: (-201.2693, 1.3169831e-02, 2.1940212e-02, 7.4104433e-02, -1.6774731e-01, 1.6544316e-01, -5.6931889e-02),
    5: (12.06836, 3.8616711e-02, 8.9732439e-03, 5.7626947e-02, -7.2966385e-02, 6.6088361e-02, 1.2061432e-03),
    6: (428.7046, -1.6154707e-01, -7.6917399e-02, 6.7839125e-02, -7.5061236e-02, 3.62788e-02, 0.0),
    7: (-102.099, -1.1669692e-01, -5.2720979e-02, 3.0356933e-02, -1.0407101e-02, 6.7949244e-03, 0.0),
    8: (6.650593, -6.9529536e-04, 1.3388608e-02, -5.853282e-02, 5.1908415e-02, -1.9657374e-02, 3.0054623e-03),
    9: (-3.823424, -8.8310794e-02, 5.9413377e-02, -3.4655529e-02, 1.2030685e-02, -1.8006271e-03, 6.6474101e-05),
    10: (-50.38361, -2.8008427e-02, -2.4369591e-03, 3.5533289e-03, -3.2022476e-04, -4.4595324e-05, 4.8603428e-06),
    11: (-8.459879, -2.7658921e-02, 7.8991709e-03, -2.1312039e-03, 3.3069609e-04, -2.4156713e-05, 5.5636876e-07),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
