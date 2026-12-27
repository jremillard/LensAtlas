"""US8630047B2/example-1: miniature camera lens, 3 elements, 2.82 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.82 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.01, None),  # 1: stop
    (1.066, 0.473, (1.525, 56)),
    (6.675, 0.403, None),
    (-1.881, 0.3, (1.6142, 26)),
    (111.996, 0.233, None),  # 5
    (1.355, 1.036, (1.525, 56)),
    (2.078, 0.3, None),
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 0.34, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.509e-02, -2.582e-01, 1.002e+00, -1.583e+00, 0.0, 0.0, 0.0),
    3: (0.0, 2.379e-02, -8.082e-01, 2.826e+00, -4.581e+00, 0.0, 0.0, 0.0),
    4: (0.0, -6.315e-01, 2.666e-01, 1.399e+01, -7.833e+01, 1.823e+02, -1.657e+02, 0.0),
    5: (0.0, -1.248e+00, 3.316e+00, -2.896e+00, -4.269e+00, 1.467e+01, -1.081e+01, 0.0),
    6: (-13.26, -4.296e-01, 1.795e-01, 9.618e-02, 2.308e-02, -2.948e-01, -3.504e-02, 1.706e-01),
    7: (0.7369, -2.599e-01, 6.944e-02, -1.588e-02, -9.679e-03, 2.437e-03, 2.126e-03, -9.322e-04),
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
