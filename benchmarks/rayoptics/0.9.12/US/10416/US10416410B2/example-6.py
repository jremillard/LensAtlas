"""US10416410B2/example-6: camera lens, 10 elements, 32.825 mm, f/2.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 32.825 / 2.21

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (72.09298, 1.2, (1.72916, 54.68)),  # 1
    (16.66039, 3.0, None),
    (58.53799, 1.8, (1.95906, 17.47)),
    (98.28598, 1.0, None),
    (15.3037, 5.584, (1.59522, 67.73)),  # 5
    (-181.08854, 5.0, None),
    (0.0, 4.613, None),  # 7: stop
    (-31.7208, 1.6, (1.68893, 31.08)),
    (47.93037, 0.7, None),
    (-206.84263, 3.01, (1.816, 46.62)),  # 10
    (-12.50828, 1.21, (1.69895, 30.13)),
    (25.94581, 4.25, (1.883, 40.76)),
    (-15.41909, 2.664, None),
    (-19.33345, 1.9, (1.854, 40.38)),
    (-38.88273, 5.359, None),  # 15
    (-24.14504, 1.26, (1.62041, 60.29)),
    (0.0, 3.421, (2.00069, 25.46)),
    (-54.22504, 13.198, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.0, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (0.0, 2.0144128e-05, -1.5551729e-04, 1.4996655e-05, -2.6401283e-06, -1.7482991e-07, 1.2601894e-08, 2.0371868e-09, 2.6285092e-10, -1.6182848e-11, -7.2590626e-12, -7.7929735e-13, -3.6099796e-14, 4.9828951e-15, 1.8226043e-15, 2.3960876e-16, 3.1436736e-17, -6.5594774e-19, -1.0318799e-18),
    9: (0.0, 5.7979654e-05, 4.4444943e-05, -1.8947844e-06, 9.4758382e-07, -6.3038027e-08, -1.4763895e-09, -2.0953789e-09, 1.1455002e-10, -1.9532978e-11, 3.2944397e-12, 3.9502238e-13, 2.7405249e-14, 1.7449243e-15, -1.3255013e-15, 8.3248653e-18, -1.8410642e-17, 2.0613372e-18, 3.1503643e-22),
    14: (0.0, 3.6599063e-05, -1.3561229e-05, 1.5507403e-04, -6.7050662e-05, 2.3363662e-05, -4.2760146e-06, -5.4177365e-07, 3.7955889e-07, -3.7110368e-08, -8.3799837e-09, 1.7678112e-09, 3.7189363e-11, -2.988818e-11, 1.0082214e-12, 2.2513405e-13, -1.348219e-14, -6.2514994e-16, 4.6986309e-17),
    15: (0.0, 1.1433402e-04, -2.7443178e-04, 2.3853446e-04, -2.0553213e-05, -1.841044e-05, 5.2693723e-06, 4.5536827e-08, -2.0246538e-07, 2.0125925e-08, 2.7029379e-09, -5.2903246e-10, -4.4592137e-12, 5.4435737e-12, -1.9121986e-13, -2.2456072e-14, 1.3983374e-15, 1.9713215e-17, -2.3078668e-18),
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
