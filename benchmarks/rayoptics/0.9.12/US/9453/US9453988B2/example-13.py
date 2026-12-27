"""US9453988B2/example-13: camera lens, 6 elements, 4.69 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.69 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-22.0052, 0.9, (1.58913, 61.1)),  # 1
    (3.5922, 2.27409, None),
    (8.0363, 3.85, (1.83481, 42.7)),
    (-7.3552, -0.1, None),
    (0.0, 1.31179, None),  # 5: stop
    (-732.6867, 0.7, (1.6336, 23.6)),
    (3.419, 0.6, None),
    (11.0368, 1.94421, (1.53114, 55.4)),
    (-4.6112, 0.18, None),
    (6.3978, 2.35, (1.53114, 55.4)),  # 10
    (-16.0027, 0.7, None),
    (-8.9468, 0.7, (1.6336, 23.6)),
    (0.0, 0.05, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 2.95348, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, 1.5400572e-02, -5.6085666e-02, 1.6207147e-02, 3.074071e-03, -2.2465912e-03, 3.1729655e-04, 0.0, 0.0),
    7: (-1.0, 4.2760434e-03, -3.5861708e-02, -4.1717543e-03, 1.5729546e-02, -6.1925687e-03, 6.8377284e-04, 7.7273291e-05, -1.4400348e-05),
    8: (0.0, 0.0, 3.0081458e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.0, 6.1762046e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, 1.3367745e-03, 7.8618033e-04, 4.0502635e-03, -2.665029e-03, 7.2962556e-04, -7.0745818e-05, 0.0, 0.0),
    11: (0.0, 6.0625583e-03, -1.3742771e-02, 1.0660019e-02, -3.9508039e-03, 8.6294777e-04, -6.8442808e-05, 0.0, 0.0),
    12: (-1.0, -1.5730696e-02, 2.7415285e-02, -2.787587e-02, 1.4653916e-02, 3.8805195e-03, 4.096454e-04, 0.0, 0.0),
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
