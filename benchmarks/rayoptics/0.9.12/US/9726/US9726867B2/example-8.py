"""US9726867B2/example-8: wide-angle lens, 10 elements, 4.2 mm, f/1.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 4.2 / 1.62

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.1018, 1.2042, (1.58313, 59.38)),  # 1
    (11.8243, 5.8854, None),
    (95.2043, 1.1119, (1.62041, 60.29)),
    (13.3171, 8.2226, None),
    (-61.3749, 3.2742, (1.59522, 67.74)),  # 5
    (14.156, 4.0787, (1.7495, 35.28)),
    (-33.8617, 0.2679, None),
    (-24.9566, 0.8264, (1.717, 47.92)),
    (-2495.7151, 14.4447, None),
    (0.0, 8.2572, None),  # 10: stop
    (13.1377, 3.3664, (1.497, 81.61)),
    (-56.8483, 0.9131, None),
    (-392.7156, 0.7789, (1.48749, 70.23)),
    (9.0, 5.797, (1.497, 81.54)),
    (-14.2339, 0.3713, None),  # 15
    (37.8029, 0.9975, (1.72047, 34.71)),
    (7.4369, 4.6759, (1.497, 81.54)),
    (-68.3241, 7.1084, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 4.5555, None),  # 20
]

ASPHERES = {  # surface: K, A4, A5, ... A10
    11: (0.4893357, 6.3727187e-06, -4.8150292e-05, 9.992508e-06, -4.454298e-07, -5.418094e-08, -6.0591443e-09, 9.7922643e-10),
    12: (-21.202093, 2.4173847e-04, -5.2494072e-05, 1.0419921e-05, 2.8188904e-08, -1.3134799e-07, -5.1844241e-09, 1.4196949e-09),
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
print(json.dumps(out))
