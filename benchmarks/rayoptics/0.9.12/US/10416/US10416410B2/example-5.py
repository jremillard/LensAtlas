"""US10416410B2/example-5: camera lens, 10 elements, 28.409 mm, f/2.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 28.409 / 2.14

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (99.34047, 1.2, (1.72916, 54.68)),  # 1
    (16.73783, 5.344, None),
    (70.71428, 1.8, (1.95906, 17.47)),
    (116.11504, 1.0, None),
    (16.77733, 5.584, (1.59522, 67.73)),  # 5
    (-114.10029, 5.0, None),
    (0.0, 4.613, None),  # 7: stop
    (-47.47631, 1.6, (1.68893, 31.08)),
    (42.25305, 0.7, None),
    (-1216.23562, 3.01, (1.816, 46.62)),  # 10
    (-13.11196, 1.21, (1.69895, 30.13)),
    (72.82926, 4.25, (1.883, 40.76)),
    (-14.8805, 2.664, None),
    (-17.41817, 1.9, (1.7495, 35.33)),
    (-51.31171, 5.359, None),  # 15
    (-24.99882, 1.26, (1.54072, 47.23)),
    (59.6803, 3.421, (1.883, 40.76)),
    (-54.17958, 13.194, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.0, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (0.0, -2.6358151e-05, -1.6007327e-04, 8.2838372e-06, -1.47043e-06, -1.5245859e-07, 2.6691388e-09, 1.7367497e-09, 1.664792e-10, -4.8323813e-12, -3.1933715e-12, -5.282009e-13, -5.0506382e-14, -1.3478646e-15, 8.1070575e-16, 1.8278972e-16, 2.5215966e-17, 1.3526914e-18, -7.4721794e-19),
    9: (0.0, 9.9932268e-06, 2.6916593e-05, -7.9207287e-07, 3.950249e-07, 7.691964e-09, -2.9265854e-09, -6.9829293e-10, -3.2894542e-11, -1.6774231e-12, 4.4940648e-13, 9.8811163e-14, 1.2968172e-14, 4.0300104e-16, -1.5921352e-16, 7.3347944e-18, -1.587936e-18, -4.6379223e-19, 3.4489233e-20),
    14: (0.0, 3.0169272e-04, -2.456039e-05, 1.4856131e-04, -6.6107467e-05, 2.343233e-05, -4.2881216e-06, -5.4066612e-07, 3.792481e-07, -3.7095156e-08, -8.3828509e-09, 1.7694057e-09, 3.686547e-11, -2.9877043e-11, 1.0018665e-12, 2.2788069e-13, -1.3506584e-14, -6.8067052e-16, 5.0860833e-17),
    15: (0.0, 3.9921915e-04, -3.0965443e-04, 2.3830248e-04, -2.0997155e-05, -1.8280457e-05, 5.3022501e-06, 3.7550468e-08, -2.022781e-07, 2.0097257e-08, 2.7059801e-09, -5.2932595e-10, -4.3173861e-12, 5.4613956e-12, -1.8980798e-13, -2.3285343e-14, 1.3803715e-15, 2.6571022e-17, -2.3612604e-18),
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
