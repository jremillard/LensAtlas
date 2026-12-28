"""US9019634B2/example-16: camera lens, 6 elements, 0.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.99 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.1124, 1.6501, (1.883, 40.8)),  # 1
    (4.0933, 2.99994, None),
    (33.6358, 1.09016, (1.5339, 55.9)),
    (1.4401, 1.3856, None),
    (-21.7237, 1.87072, (1.6335, 23.6)),  # 5
    (-4.5851, 0.92811, None),
    (0.0, 0.22003, None),  # 7: stop
    (3.7852, 2.39072, (1.6779, 55.3)),
    (-3.7298, 0.43934, None),
    (-2.986, 0.69063, (1.9229, 18.9)),  # 10
    (11.7354, 0.16466, None),
    (3.2575, 1.88242, (1.5339, 55.9)),
    (-1.8817, 2.12592, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.07249, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-1.0, 1.1302555e-03, -5.3976596e-04, -6.2349115e-04, -1.1101261e-04, 2.3248838e-04, -7.5861402e-05),
    4: (-1.0, -1.0522044e-02, -1.2126094e-03, 1.1514267e-03, 3.6998641e-03, 8.0245799e-04, -4.5300885e-04),
    5: (-1.0, -7.4230886e-04, -2.7882029e-03, 6.3302767e-04, 1.3127481e-03, 6.2489482e-04, -3.0902174e-05),
    6: (-1.0, -1.0109178e-02, 6.1935181e-03, 7.5235935e-04, -1.2664325e-03, -8.2892812e-04, 5.5270229e-04),
    12: (-1.0, -4.8769728e-03, -4.8948942e-03, 5.6024397e-04, 1.3410211e-03, 5.9856313e-04, -1.2329356e-04),
    13: (-1.0, 1.0047645e-02, 1.3538766e-02, 2.5457521e-03, 4.2529876e-05, 1.0296145e-04, 4.4379556e-04),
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
