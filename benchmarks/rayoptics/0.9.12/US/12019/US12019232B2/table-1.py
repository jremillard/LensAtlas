"""US12019232B2/table-1: miniature camera lens, 2 elements, 0.385 mm, f/2.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10.0
STOP = 1
EPD = 0.385 / 2.76

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.039083, None),  # 1: stop
    (-5.518499, 0.396347, (1.851, 40.1)),
    (-0.360885, 0.017873, None),
    (-0.458848, 0.430578, (1.851, 40.1)),
    (-0.352798, 0.05, None),  # 5
    (0.0, 0.21, (1.517, 64.21)),
    (0.0, 0.153863, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (49.999098, -4.847456e+00, -5.07172e+02, 1.289472e+04, 1.843671e+05, -1.876634e+07),
    3: (-6.805635, -3.738569e+00, -3.711547e+01, 4.236333e+02, -4.888397e+03, 3.204418e+04),
    4: (-12.25898, 2.78859e-02, -4.45713e+01, 2.147507e+02, 1.74733e+03, -6.953613e+03),
    5: (-2.872556, -1.765773e+00, -4.579382e+00, 1.409523e+02, -9.42151e+02, 2.257683e+03),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT_DISTANCE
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
