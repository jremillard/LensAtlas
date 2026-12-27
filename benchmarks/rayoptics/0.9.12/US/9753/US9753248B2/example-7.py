"""US9753248B2/example-7: camera lens, 5 elements, 4.63 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.63 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.001, 1.0, (1.755, 52.3)),  # 1
    (3.0793, 2.1, None),
    (7.0079, 3.82, (1.83481, 42.7)),
    (-6.4679, -0.1, None),
    (0.0, 1.9999, None),  # 5: stop
    (-2.5212, 0.75, (1.63355, 23.6)),
    (5.6785, 0.1833, None),
    (4.2116, 1.756, (1.53159, 55.4)),
    (-6.3035, 0.2285, None),
    (3.5504, 1.7801, (1.53159, 55.4)),  # 10
    (0.0, 4.5, None),
    (0.0, 1.1, (1.5168, 64.2)),
    (0.0, 0.0752, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, -7.0064335e-03, 1.1086219e-02, 6.4929591e-04, -1.0343992e-03, -2.5257028e-04, 1.1206013e-04, 5.7778619e-05, -3.2184804e-05),
    7: (-1.0, -1.7780435e-02, -9.0156893e-04, 2.2051457e-03, -1.783632e-04, 7.5186035e-05, -1.5953957e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -1.1035257e-02, 4.9965325e-03, -3.5864144e-04, -1.8951648e-04, -8.7447815e-05, 1.5592921e-05, 4.8136569e-05, -1.4509871e-05),
    9: (0.2275186, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, -9.0705078e-04, -7.6494641e-03, 1.1086861e-03, 3.328357e-04, -1.2479688e-04, 9.961112e-06, 0.0, 0.0),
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
