"""US9933598B2/example-4: wide-angle lens, 6 elements, 2.68 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.68 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.559, 1.0, (1.804, 46.58)),  # 1
    (4.0574, 1.465, None),
    (40.5416, 0.9482, (1.53112, 55.3)),
    (3.7753, 1.8645, None),
    (-125000.0, 2.1, (1.804, 46.58)),  # 5
    (-7.0588, 1.7783, None),
    (0.0, 0.8094, None),  # 7: stop
    (-43.0589, 1.2665, (1.53112, 55.3)),
    (-7.5443, 0.9121, None),
    (5.0213, 2.7091, (1.61881, 63.85)),  # 10
    (-3.2613, 0.135, None),
    (-4.168, 1.0, (1.92286, 18.9)),
    (-37.7672, 3.8616, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    3: (0.0, 1.9067861e-17, 2.7642166e-02, -1.1923954e-02, 2.8712835e-03, -2.491053e-04, -1.982728e-04, 6.7905072e-05, -6.4696913e-06),
    4: (0.0, -1.1472075e-17, 2.9813577e-02, -9.0433379e-03, 2.6158786e-03, -3.3854418e-04, -3.9954139e-04, 5.0193958e-05, 1.0576577e-05),
    8: (0.0, 2.5339524e-17, -3.0406206e-03, -1.2830141e-02, 1.675388e-02, -1.053446e-02, 1.5151759e-03, 1.0489993e-03, -3.7710768e-04),
    9: (0.0, 0.0, -1.2103032e-02, -4.389095e-03, 7.1229371e-03, -4.0458756e-03, 6.5683833e-04, 2.1287808e-04, -8.0300094e-05),
    10: (0.0, -5.2738271e-19, -5.6325722e-03, -6.889445e-04, 1.5745687e-03, -3.3373649e-04, -1.0274161e-04, 6.3400512e-05, -6.3728663e-06),
    11: (0.0, 0.0, 7.9163705e-03, 1.6559227e-03, -2.0202857e-03, 9.4485462e-04, -4.751307e-05, -9.1323672e-05, 2.5896587e-05),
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
