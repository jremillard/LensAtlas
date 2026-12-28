"""US8547649B2/embodiment-1: miniature camera lens, 5 elements, 3.69 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.69 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.845499, 0.997785, (1.535, 56)),
    (-2.69737, 0.031718, None),
    (4.709608, 0.314456, (1.632, 23)),
    (1.928305, 0.615746, None),  # 5
    (-2.42354, 0.740778, (1.535, 56)),
    (-1.05964, 0.034467, None),
    (-7.75401, 0.406171, (1.632, 23)),
    (-51.0272, 0.041449, None),
    (1.901796, 0.439878, (1.535, 56)),  # 10
    (0.885483, 0.40108, None),
    (0.0, 0.21, (1.5168, 64.167336)),
    (0.0, 0.73961, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-5.55074, -1.1793128e-02, -8.997465e-03, -3.5703717e-02, 1e-02),
    3: (0.954687, -8.3408296e-02, 9.5396616e-02, -5.4189771e-02, 2.863388e-03),
    4: (11.89479, -1.4644683e-01, 1.03507e-01, -4.745912e-03, -1.3769836e-02),
    5: (-1.77103, -3.5648e-02, 1.351734e-03, 4.2839424e-02, -1.5519036e-02),
    6: (-8.48652, -8.497149e-03, 3.9390254e-02, -2.3223567e-02, 5.723045e-03),
    7: (-2.80434, 1.71236e-03, -2.1513569e-02, 2.1212353e-02, -3.56209e-03),
    8: (-983.984, 3.65087e-02, -3.9028705e-02, 7.040743e-03, -9.34125e-04),
    9: (678.4531, 2.85167e-02, -3.1668274e-02, 3.283609e-03, 4.13163e-04),
    10: (-36.9833, -6.893151e-02, 1.0119e-04, 3.24649e-03, -3.08073e-04),
    11: (-5.76633, -6.5707402e-02, 1.4496323e-02, -1.738823e-03, 4.28e-05),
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
print(json.dumps(out))
