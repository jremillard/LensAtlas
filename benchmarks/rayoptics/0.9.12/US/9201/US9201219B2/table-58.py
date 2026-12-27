"""US9201219B2/table-58: camera lens, 10 elements, 89.37 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 89.37 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (155.398, 2.5, (1.70154, 41.2)),  # 1
    (37.772, 16.03, None),
    (57.814, 6.31, (1.80518, 25.5)),
    (282.286, 3.27, None),
    (60.821, 7.41, (1.497, 81.6)),  # 5
    (-115.678, 8.87, None),
    (-169.067, 1.8, (1.80518, 25.5)),
    (106.362, 4.37, None),
    (0.0, 6.96, None),  # 9: stop
    (-34.513, 2.0, (1.7495, 35)),  # 10
    (274.491, 8.64, (1.497, 81.6)),
    (-31.492, 0.63, None),
    (97.553, 4.96, (1.80139, 45.5)),
    (-115.663, 9.89, None),
    (-615.431, 1.65, (1.51742, 52.2)),  # 15
    (66.861, 3.56, None),
    (126.336, 5.3, (1.8061, 33.3)),
    (-87.112, 7.24, None),
    (-70.372, 1.65, (1.6727, 32.2)),
    (244.535, 67.44279, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 9.759e-07, 2.538e-10),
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
