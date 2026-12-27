"""US9256059B2/example-6: camera lens, 18 elements, 18.5 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 18.5 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (56.585, 2.3, (1.68447, 53.68)),  # 1
    (22.605, 5.75, None),
    (41.517, 0.08, (1.514, 53)),
    (31.0, 1.8, (1.61797, 63.4)),
    (18.696, 8.04, None),  # 5
    (427.972, 1.7, (1.8042, 46.5)),
    (28.437, 0.08, (1.514, 53)),
    (23.478, 7.12, None),
    (42.076, 5.19, (1.68893, 31.16)),
    (-156.518, 26.86, None),  # 10
    (40.556, 2.0, (1.83481, 42.72)),
    (21.529, 0.01, (1.514, 42.8)),
    (21.529, 3.68, (1.5977, 51.25)),
    (-199.895, 6.07, None),
    (0.0, 1.9, None),  # 15: stop
    (20.614, 6.63, (1.55421, 50.56)),
    (-26.708, 0.01, (1.514, 42.8)),
    (-26.708, 2.5, (1.83481, 42.72)),
    (-82.29, 1.0, None),
    (51.558, 1.94, (1.83481, 42.72)),  # 20
    (11.479, 0.01, (1.514, 42.8)),
    (11.479, 6.78, (1.497, 81.6)),
    (-26.044, 0.01, (1.514, 42.8)),
    (-26.044, 2.0, (1.78347, 45.49)),
    (60.275, 1.45, None),  # 25
    (1000.07, 4.25, (1.58313, 59.39)),
    (-24.363, 37.7, None),
    (0.0, 1.9, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.626, 1.579e-05, -2.108e-09, -1.058e-12, 3.548e-14, -2.952e-17, -9.759e-21),
    8: (-4.25, 3.205e-05, -1.22e-07, 2.152e-10, -3.609e-13, 1.792e-17, -9.759e-21),
    26: (0.0, 2.4e-05, 1.127e-07, 2.441e-09, 7.976e-12, 0.0, 0.0),
    27: (-13.833, -9.435e-05, 1.151e-06, -7.973e-09, 5.512e-11, 0.0, 0.0),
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
