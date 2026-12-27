"""US10802246B2/data-4: camera lens, 11 elements, 28.8 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 28.8 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-900.11, 1.0, (1.7552, 27.5)),  # 1
    (27.237, 9.93, None),
    (56.836, 4.31, (1.8515, 40.8)),
    (-67.479, 1.08, None),
    (-63.569, 1.3, (1.48749, 70.2)),  # 5
    (16.463, 5.5, (1.804, 46.6)),
    (245.867, 6.37, None),
    (0.0, 2.32, None),  # 8: stop
    (63.799, 1.9, (1.6968, 55.5)),
    (-272.023, 2.75, None),  # 10
    (-41.949, 1.3, (1.58313, 59.4)),
    (-63.818, 0.51, None),
    (-106.259, 5.02, (1.883, 40.8)),
    (-11.579, 1.0, (1.85478, 24.8)),
    (55.726, 6.59, None),  # 15
    (143.732, 7.32, (1.91082, 35.3)),
    (-33.749, 0.95, None),
    (-556.059, 3.57, (1.72916, 54.7)),
    (-59.257, 8.89, None),
    (-29.069, 1.7, (1.85478, 24.8)),  # 20
    (-132.084, 7.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -4.74741e-05, -1.39075e-07, 2.72538e-10, -2.76189e-12),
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
