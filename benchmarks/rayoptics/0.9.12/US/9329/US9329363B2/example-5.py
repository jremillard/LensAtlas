"""US9329363B2/example-5: miniature camera lens, 5 elements, 3.815 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.815 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.045, None),  # 1: stop
    (2.07257, 0.743, (1.54488, 54.87)),
    (-3.0078, 0.1, None),
    (-8.40369, 0.25, (1.63351, 23.63)),
    (4.00004, 0.559, None),  # 5
    (-1.78418, 0.65, (1.54488, 54.87)),
    (-0.95545, 0.1, None),
    (-8.30585, 0.397, (1.63351, 23.63)),
    (-10.11777, 0.198, None),
    (10.65146, 0.378, (1.54488, 54.87)),  # 10
    (1.24681, 0.5, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.614, None),
]

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9
    2: (-10.2025569, -3.5990526e-02, 9.141155e-01, -2.9799887e+00, 4.4354086e+00, -3.3838361e+00, 9.1849741e-01),
    3: (6.9517335, -5.6984996e-02, 3.0019403e-01, -2.0988416e+00, 4.3150532e+00, -3.7779373e+00, 1.2297056e+00),
    4: (9.950525, 5.1905829e-02, 4.5746229e-02, -1.2710359e+00, 2.4020925e+00, -1.539532e+00, 3.5339965e-01),
    5: (-21.000005, 2.1308376e-01, -3.3815339e-01, 5.0457693e-01, -7.3338421e-01, 6.8904497e-01, -2.1124122e-01),
    6: (-3.4312215, -5.032244e-02, 1.1694075e-02, 2.7478187e-01, -3.4423354e-01, 1.8545251e-01, -4.687914e-02),
    7: (-3.7486234, -2.1497871e-01, 2.2122702e-01, 5.332525e-02, -2.5497961e-01, 2.8402806e-01, -1.0372649e-01),
    8: (-20.999995, 1.5639684e-01, -3.1230146e-01, 3.8832257e-01, -3.139604e-01, 1.3494397e-01, -2.2825654e-02),
    9: (12.398206, 2.0843601e-02, -1.522193e-01, 3.055313e-01, -2.6634977e-01, 1.0547833e-01, -1.550625e-02),
    10: (10.470652, -1.4184505e-01, -8.7702897e-02, 3.0658147e-01, -2.2762705e-01, 7.2947256e-02, -8.8450707e-03),
    11: (-5.1357361, -2.1937131e-01, 2.2814255e-01, -1.0731934e-01, 2.5055014e-02, -2.3520886e-03, -4.1631829e-05),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
