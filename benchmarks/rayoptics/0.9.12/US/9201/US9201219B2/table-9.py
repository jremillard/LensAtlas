"""US9201219B2/table-9: camera lens, 11 elements, 90.07 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 90.07 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (396.791, 2.0, (1.7433, 49.2)),  # 1
    (41.655, 14.13, None),
    (55.722, 7.34, (1.8045, 39.6)),
    (925.902, 4.33, None),
    (79.513, 6.8, (1.497, 81.6)),  # 5
    (-130.947, 8.61, None),
    (-270.69, 1.45, (1.6398, 34.6)),
    (34.89, 4.44, (1.84666, 23.8)),
    (71.321, 6.22, None),
    (0.0, 6.75, None),  # 10: stop
    (-37.654, 1.4, (1.72825, 28.3)),
    (64.373, 9.5, (1.497, 81.6)),
    (-36.125, 1.51, None),
    (56.221, 5.74, (1.80139, 45.5)),
    (-183.527, 5.68, None),  # 15
    (224.032, 1.5, (1.6727, 32.2)),
    (45.955, 5.03, None),
    (126.696, 5.01, (1.80518, 25.5)),
    (-90.517, 3.7, None),
    (-107.635, 1.45, (1.70154, 41.2)),  # 20
    (148.223, 70.111709, None),
]

ASPHERES = {  # surface: K, A4
    15: (0.0, 1.461e-06),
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
