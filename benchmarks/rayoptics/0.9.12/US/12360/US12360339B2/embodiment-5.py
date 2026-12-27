"""US12360339B2/embodiment-5: camera lens, 8 elements, 20.1 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 20.1 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (370.091, 1.2, (1.6516, 58.5)),  # 1
    (10.962, 11.82, None),
    (23.532, 2.35, (1.816, 46.6)),
    (-261.263, 1.97, None),
    (0.0, 1.8, None),  # 5: stop
    (55.0, 6.46, (1.816, 46.6)),
    (-9.617, 0.91, (1.90366, 31.3)),
    (-22.024, 4.64, None),
    (-15.178, 0.92, (1.69895, 30.1)),
    (37.405, 3.54, (1.59282, 68.6)),  # 10
    (-45.47, 2.59, None),
    (-18.407, 2.1, (1.5311, 55.9)),
    (-15.903, 6.8, None),
    (111.462, 5.73, (1.51633, 64.1)),
    (-53.364, 11.16, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (-1.0, -4.23116e-05, -3.29069e-07, 3.49757e-08, -2.97301e-10, 7.14062e-13, 0.0),
    13: (-1.0, 5.00081e-05, -5.09273e-07, 3.35843e-08, -2.22271e-10, 2.0327e-13, 1.10164e-15),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
