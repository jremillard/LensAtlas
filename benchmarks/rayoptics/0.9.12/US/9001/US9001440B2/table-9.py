"""US9001440B2/table-9: camera lens, 10 elements, 60.25 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 60.25 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (229.172, 1.5, (1.8042, 46.5)),  # 1
    (28.742, 3.74, None),
    (27.868, 5.93, (1.8042, 46.5)),
    (-126.789, 0.2, None),
    (30.891, 3.9, (1.72916, 54.7)),  # 5
    (68.656, 1.13, None),
    (-303.885, 1.2, (1.54072, 47.2)),
    (32.914, 5.89, None),
    (0.0, 3.0, None),  # 9: stop
    (-24.477, 1.2, (1.6727, 32.2)),  # 10
    (31.658, 4.39, (1.497, 81.6)),
    (-49.563, 0.68, None),
    (60.873, 3.33, (1.8042, 46.5)),
    (-38.41, 3.0, None),
    (154.72, 1.2, (1.59282, 68.6)),  # 15
    (36.933, 4.98, None),
    (-125.739, 3.73, (1.7995, 42.3)),
    (-37.452, 2.65, None),
    (-30.59, 1.2, (1.51742, 52.2)),
    (-95.184, 37.173107, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 8.142e-06, 7.676e-09),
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
