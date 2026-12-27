"""US10606028B2/embodiment-9: wide-angle lens, 6 elements, 1.079 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.079 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.38191, 0.299523, (1.535218, 56.11525)),  # 1
    (0.589774, 1.036786, None),
    (4.36202, 0.654844, (1.650958, 21.51361)),
    (-71.2856, 0.151471, None),
    (0.0, 0.009673, None),  # 5: stop
    (1.433855, 0.772687, (1.535218, 56.11525)),
    (-1.5607, 0.142559, None),
    (-1.91299, 0.23948, (1.650958, 21.51361)),
    (2.517628, 0.049512, None),
    (1.854278, 0.848614, (1.690034, 52.75338)),  # 10
    (-1.85428, 0.064973, None),
    (-71.4383, 0.36943, (1.650958, 21.51361)),
    (11.98809, 0.502863, None),
    (0.0, 0.21, (1.523303, 54.5172)),
    (0.0, 0.4, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-5.67797, -2.1236998e-02, -2.4873e-04, 4.49741e-04),
    2: (-0.87933, 1.0055289e-01, 8.6086021e-02, -1.0556388e-01),
    3: (6.916278, 6.643672e-03, 3.0193066e-02, 2.3172548e-02),
    4: (0.0, -8.1970046e-02, 1.8152266e-01, 8.6660306e-02),
    6: (-2.59988, -6.6820711e-02, 2.5834805e-01, -1.6427571e-01),
    7: (-0.56669, 8.4611e-03, -6.0853609e-02, -2.7662359e-02),
    8: (-12.7703, -7.2061685e-02, -6.3544996e-02, -2.5359468e-01),
    9: (-12.7071, 1.6973449e-01, -2.5477337e-01, 9.3539036e-02),
    10: (-0.76722, -1.6121617e-02, -1.1564181e-02, 1.4182496e-02),
    11: (-0.76722, 1.6121617e-02, 1.1564181e-02, -1.4182496e-02),
    12: (-1203.7, -3.1825343e-01, 1.5927068e-01, -8.9927038e-02),
    13: (-88.1459, -1.8191938e-01, 1.8385491e-01, -2.4719712e-02),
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
