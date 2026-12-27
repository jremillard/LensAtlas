"""US8654242B2/example-6: miniature camera lens, 5 elements, 3.835 mm, f/2.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.835 / 2.81

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.236, 0.647, (1.5447, 56.15)),  # 1
    (-42.678, 0.033, None),
    (0.0, 0.06, None),  # 3: stop
    (2.357, 0.3, (1.632, 23.41)),
    (1.36, 0.524, None),  # 5
    (7.395, 1.121, (1.5447, 56.15)),
    (-1.941, 0.357, None),
    (-1.344, 0.527, (1.583, 29.9)),
    (-0.872, 0.278, None),
    (-1.806, 0.4, (1.583, 29.9)),  # 10
    (2.033, 0.4, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.251, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.48416, 6.2022e-03, 1.2688e-02, -2.0923e-02, 3.8887e-02, -2.2333e-02, 8.0946e-03),
    2: (30.0, 1.8148e-02, 4.5831e-02, 2.1614e-02, 4.785e-02, -3.1321e-01, 3.4145e-01),
    4: (-7.9264, -7.7259e-02, 1.4459e-01, -2.1988e-01, 7.8239e-02, 5.3451e-01, -6.6564e-01),
    5: (-4.2977, 1.724e-02, 5.2157e-03, -4.3614e-02, 1.2269e-01, -1.3591e-01, 5.2619e-02),
    6: (-21.871, -1.4041e-03, 3.9112e-03, 3.2744e-03, -6.5404e-03, 4.0016e-03, -6.3046e-04),
    7: (-0.64925, 2.1294e-02, -3.0928e-02, 1.2773e-02, 2.0293e-03, -3.9101e-03, 1.2154e-03),
    8: (-0.3817, 7.0768e-04, 5.1133e-02, 2.196e-03, -3.6e-03, -1.3145e-04, 2.9503e-04),
    9: (-2.8083, -1.2292e-01, 7.5377e-02, -5.1493e-03, -1.7963e-04, -6.6572e-04, 1.0588e-04),
    10: (-9.1558, -8.8401e-02, 1.9664e-02, 7.6076e-04, -5.4302e-04, 1.9121e-04, -3.1131e-05),
    11: (-16.462, -5.0043e-02, 1.1612e-02, -2.7922e-03, 4.8456e-04, -5.072e-05, 2.3128e-06),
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
