"""US10739557B2/example-4: camera lens, 9 elements, 22.71 mm, f/2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 22.71 / 2.46

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (62.50346, 1.2, (1.48749, 70.24)),  # 1
    (9.96183, 6.611, None),
    (14.68479, 3.84, (1.816, 46.62)),
    (-18.48788, 0.9, (1.5927, 35.31)),
    (-971.96239, 3.086, None),  # 5
    (0.0, 2.021, None),  # 6: stop
    (-15.88887, 0.9, (1.72825, 28.46)),
    (21.96464, 2.026, (1.62092, 60.35)),
    (-80.20908, 0.5, None),
    (72.45287, 2.603, (1.6935, 53.2)),  # 10
    (-13.59296, 3.58, None),
    (-5.55554, 1.629, (1.58313, 59.46)),
    (-8.57512, 4.31, None),
    (-85.58746, 1.2, (1.94595, 17.98)),
    (387.15199, 0.15, None),  # 15
    (33.18599, 3.996, (1.90366, 31.31)),
    (-268.38356, 7.0, None),
    (0.0, 2.8, (1.5168, 64.2)),
    (0.0, 1.764, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A19
    10: (-1.0, 3.3925177e-04, -5.2745779e-04, 4.2024877e-04, -1.1562041e-04, -1.8158078e-05, 1.7202824e-05, -1.5188795e-06, -9.3667453e-07, 1.693729e-07, 2.5704502e-08, -6.7721864e-09, -3.6247267e-10, 1.3914117e-10, 2.2869089e-12, -1.4706622e-12, -3.7130868e-15, 6.3342203e-15),
    11: (-1.0, 6.8690976e-04, -6.1122147e-04, 3.0350201e-04, 1.1843907e-05, -4.7964248e-05, 1.0098062e-05, 2.463066e-06, -1.0479442e-06, -1.217922e-08, 4.4113205e-08, -2.7436668e-09, -9.2897221e-10, 9.3549536e-11, 9.6320963e-12, -1.2129025e-12, -3.9796652e-14, 5.7328465e-15),
    12: (-1.0, 2.786694e-04, 1.0912509e-03, 3.7191439e-04, -2.0989596e-04, 4.2487703e-05, 7.8240299e-06, -4.9533244e-06, 3.1945555e-07, 1.6976848e-07, -2.5753811e-08, -2.1593965e-09, 6.1083638e-10, -1.703908e-12, -6.3644456e-12, 2.5701046e-13, 2.482575e-14, -1.5223791e-15),
    13: (-1.0, -7.1440831e-04, 2.0308121e-03, -5.3394525e-04, 1.4489887e-04, -2.3538628e-06, -9.5952429e-06, 2.1668545e-06, 1.049135e-08, -7.6013685e-08, 8.9115015e-09, 8.4352945e-10, -2.2027934e-10, 2.0242399e-12, 2.1109568e-12, -9.7110157e-14, -7.3349333e-15, 4.8113949e-16),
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))
