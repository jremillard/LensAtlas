"""US8730590B1/embodiment-2: miniature camera lens, 4 elements, 2.46 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.46 / 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number) or index
    (0.0, 0.057, None),  # 1: stop
    (1.43, 0.586, (1.528, 3.17)),
    (8.445, 0.405, None),
    (75.274, 0.255, (1.616, 22.79)),
    (-17.225, 0.139, None),  # 5
    (-1.198, 0.593, (1.528, 88.51)),
    (-1.367, 0.03, None),
    (1.038, 0.708, (1.528, 32.96)),
    (0.844, 0.522, None),
    (0.0, 0.2, 1.51),  # 10
    (0.0, 0.129, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.6106, 7.557e-02, -2.7102e-02, -2.7748e-01, 7.466e-01, -1.076e+00, -3.4791e-01, 3.0305e-01),
    3: (72.421, -1.3713e-01, -2.0497e-01, 4.0615e-02, -1.2178e-01, -4.5766e-01, 1.9063e-01, 1.6364e-01),
    4: (30.0, -2.4858e-01, -7.3171e-01, -9.4164e-01, 4.8044e+00, -4.642e+00, -3.1559e-01, 2.2136e+00),
    5: (-30.0, 6.2278e-01, -1.9437e+00, 1.5206e+00, 2.5976e-01, -4.8427e-01, 1.1586e-02, 4.3158e-02),
    6: (-15.891, 6.651e-01, -7.9669e-01, -1.0213e+00, 2.429e+00, -1.3697e+00, -1.2558e-02, 1.8568e-01),
    7: (-0.29351, -7.6557e-03, -1.2431e-01, 2.5887e-01, -1.8572e-01, 1.7789e-02, 5.7667e-03, 3.165e-02),
    8: (-6.8987, -6.6669e-02, -5.3007e-01, 7.6922e-01, -5.3925e-01, 2.3275e-01, -5.7972e-02, 6.2233e-03),
    9: (-2.42, -1.7675e-01, 2.6299e-02, 6.53e-02, -6.2332e-02, 2.6272e-02, -5.7117e-03, 5.2166e-04),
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
    sm.add_surface(
        [radius, thickness, *(glass if isinstance(glass, tuple) else [glass] if glass else [])]
    )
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
