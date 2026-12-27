"""US10295799B2/example-10: camera lens, 4 elements, 6.82 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.82 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.5642, 3.0, (1.90366, 31.31)),  # 1
    (0.0, 0.45, None),
    (-4.7919, 0.8, (1.6336, 23.61)),
    (4.0654, 0.3, None),
    (0.0, 0.7, None),  # 5: stop
    (-19.4015, 2.0, (1.53114, 55.44)),
    (-8.1278, 0.1, None),
    (2.7865, 2.0, (1.53114, 55.44)),
    (-45.6663, 1.2, None),
    (0.0, 1.0, (1.5168, 64.2)),  # 10
    (0.0, 2.9413, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-1.0, 2.2741981e-03, 1.3529127e-03, 1.8968717e-03, -2.9727994e-04, -8.6087094e-05, -1.1924552e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 2.6350969e-02, -7.3511189e-02, 1.2205444e-01, -1.1383144e-01, 5.7552233e-02, -1.2213049e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.0, -7.8227922e-03, 4.4374492e-02, -1.2755063e-01, 1.3562182e-01, -6.6336357e-02, 8.3035755e-03, 6.6410533e-04, 7.1255516e-04, 3.357109e-04, 7.0920147e-06, -6.461786e-05, -6.7679486e-05, -3.0328317e-05, 1.6042375e-05, -1.113927e-05, 4.1188865e-06, 4.7292792e-06, -2.0784203e-06),
    7: (-1.0, -9.6310903e-02, 3.8811439e-02, -1.9245687e-02, 2.0570617e-02, -1.4116293e-02, 3.1864261e-03, 4.178944e-05, 1.9122695e-05, -6.4046648e-06, -6.7087024e-06, -3.3798146e-06, -2.4801159e-06, -3.7190907e-07, -2.7198465e-07, 4.5766857e-07, 7.8968951e-08, 4.1901801e-08, -3.7384941e-08),
    8: (0.1600226, -8.35984e-02, 7.4248377e-03, 2.6084207e-02, -1.6676168e-02, 2.202028e-03, 2.6915348e-04, 5.7634076e-05, -9.7119742e-07, -2.043889e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
