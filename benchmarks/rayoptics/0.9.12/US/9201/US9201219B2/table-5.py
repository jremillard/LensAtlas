"""US9201219B2/table-5: camera lens, 11 elements, 90.45 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 90.45 / 2.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (473.951, 2.0, (1.6968, 55.5)),  # 1
    (42.407, 15.52, None),
    (56.655, 7.09, (1.834, 37.3)),
    (617.022, 4.08, None),
    (81.434, 8.29, (1.497, 81.6)),  # 5
    (-137.766, 6.93, None),
    (-338.338, 1.45, (1.69895, 30)),
    (31.51, 5.32, (1.80518, 25.5)),
    (85.195, 5.88, None),
    (0.0, 7.05, None),  # 10: stop
    (-39.794, 2.0, (1.7552, 27.5)),
    (67.154, 9.2, (1.497, 81.6)),
    (-37.583, 1.4, None),
    (50.849, 6.04, (1.80101, 40.9)),
    (-174.666, 5.68, None),  # 15
    (-4275.941, 1.5, (1.6727, 32.2)),
    (44.71, 5.16, None),
    (137.335, 5.35, (1.80518, 25.5)),
    (-73.119, 5.11, None),
    (-104.08, 1.45, (1.70154, 41.2)),  # 20
    (145.257, 66.757455, None),
]

ASPHERES = {  # surface: K, A4, A6
    15: (0.0, 1.916e-06, -9.666e-11),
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
