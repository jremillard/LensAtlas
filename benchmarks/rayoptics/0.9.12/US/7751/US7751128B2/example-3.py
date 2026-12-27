"""US7751128B2/example-3: camera lens, 3 elements, 2.43 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.43 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-15.444, 0.9, (1.56384, 60.31)),  # 1
    (6.251, 2.09, None),
    (-13.3, 1.4, (1.5834, 30.23)),
    (-3.534, 2.06, None),
    (0.0, 0.68, None),  # 5: stop
    (-6.766, 1.25, (1.53048, 55.72)),
    (-1.553, 1.5, None),
    (0.0, 0.3, (1.5168, 64.17)),
    (0.0, 1.57, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.57268613424e-03, 8.91094241168e-04, -7.22002307298e-05, 3.05229156678e-06),
    4: (0.0, 9.25630859075e-03, 6.46259022957e-04, -9.72484623323e-05, 6.69418858731e-06),
    6: (0.0, -5.42254845905e-02, -2.40496924714e-02, 3.08012988227e-02, -1.55448648985e-02),
    7: (0.0, 1.13237005971e-02, 6.54263204829e-04, -3.05257360566e-03, 3.17108372734e-03),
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
