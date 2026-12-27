"""US8531578B2/example-16: miniature camera lens, 4 elements, 0.88 mm, f/2.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.88 / 2.78

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.951, 1.4, (1.8042, 46.49)),  # 1
    (4.018, 3.116, None),
    (15.445, 1.0, (1.53048, 55.72)),
    (0.996, 1.356, None),
    (1.856, 1.801, (1.6028, 28.3)),  # 5
    (-4.704, 0.537, None),
    (0.0, 0.758, None),  # 7: stop
    (3.403, 1.51, (1.53048, 55.72)),
    (-1.756, 0.5, None),
    (0.0, 0.5, (1.5168, 64.2)),  # 10
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-29.172, -2.8984e-03, -1.9962e-04, 1.2592e-05, 9.2223e-07, -5.2269e-08),
    4: (-2.0, 1.6709e-01, -8.9139e-02, 2.0888e-02, -1.5288e-03, -8.6482e-05),
    5: (0.0, 8.1748e-04, -2.3735e-02, 5.8736e-03, 9.5558e-04, -6.1595e-04),
    6: (0.0, 1.9053e-02, 6.2215e-03, -8.4784e-03, 1.5257e-03, 1.8851e-04),
    8: (0.0, -6.9402e-02, 7.8209e-02, -6.7923e-02, 2.7912e-02, -4.4255e-03),
    9: (-2.0, -1.9873e-02, 2.9005e-02, -1.7074e-03, -4.7814e-03, 1.1174e-03),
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
)
print(json.dumps(out))
