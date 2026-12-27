"""US11703666B2/embodiment-5: camera lens, 6 elements, 5.327 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.327 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.436, 0.7, (1.8478, 40.12)),  # 1
    (3.351, 1.75, None),
    (-10.981, 4.8, (1.8081, 22.76)),
    (-8.073, 0.15, None),
    (0.0, 1.84, None),  # 5: stop
    (10.29, 3.328, (1.5925, 66.92)),
    (-6.867, 0.15, None),
    (52.377, 2.55, (1.7292, 54.67)),
    (-7.854, 0.7, (1.7521, 25.05)),
    (7.307, 2.613, None),  # 10
    (8.864, 4.8, (1.618, 63.41)),
    (-54.282, 1.9, None),
    (0.0, 0.9, (1.5163, 64.15)),
    (0.0, 0.97, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.6382, -5.6239e-03, 4.7467e-04, -2.7748e-05, 7.1321e-07),
    2: (-2.435, 2.5196e-04, 6.1177e-04, -5.9906e-05, 2.9538e-06),
    6: (0.0, -3.7188e-04, 7.3101e-06, -5.3021e-07, 2.7372e-08),
    7: (0.0, 6.1847e-04, 1.0525e-05, -6.7956e-07, 3.4378e-08),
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
