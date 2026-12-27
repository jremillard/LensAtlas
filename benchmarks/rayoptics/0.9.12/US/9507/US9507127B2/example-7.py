"""US9507127B2/example-7: camera lens, 7 elements, 4.85 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.85 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.2002, 0.8, (1.755, 52.3)),  # 1
    (3.6961, 1.9, None),
    (55.0693, 2.2229, (1.6889, 31.1)),
    (-12.7671, 0.3, None),
    (29.9751, 3.8589, (1.618, 63.3)),  # 5
    (-6.0355, 0.2, None),
    (0.0, 0.7499, None),  # 7: stop
    (-6.4492, 1.0, (1.7847, 26.3)),
    (15.1017, 0.6, None),
    (200.2246, 2.6815, (1.6935, 53.2)),  # 10
    (-6.0645, 0.1072, None),
    (6.6032, 3.4, (1.618, 63.3)),
    (-7.3535, 1.0969, None),
    (-4.9733, 0.8502, (1.7847, 26.3)),
    (0.0, 0.7, None),  # 15
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 2.24085, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    3: (0.0, 9.8386231e-03, -1.8422509e-02, 1.7331268e-02, -8.4402051e-03, 1.4935082e-03, 3.3546519e-04, -1.7887601e-04, 2.074478e-05, 0.0),
    10: (0.0, -1.9755946e-03, 2.4058701e-03, -2.7371272e-03, 1.1100397e-03, -2.1077791e-04, -3.589396e-05, 3.2091205e-05, -1.4897266e-05, 2.8050963e-06),
    11: (0.0, 5.4668551e-03, -8.6913399e-03, 6.2846647e-03, -1.9831987e-03, -5.4269565e-05, 1.4801958e-04, 6.527676e-06, -1.7042864e-05, 2.7217627e-06),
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
