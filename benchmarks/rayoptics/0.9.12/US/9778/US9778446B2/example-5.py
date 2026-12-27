"""US9778446B2/example-5: wide-angle lens, 9 elements, 3.67 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.67 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.8996, 0.7, (1.834807, 42.73)),  # 1
    (7.3468, 2.796, None),
    (159.9952, 0.3, (1.882023, 37.22)),
    (7.088, 1.209, None),
    (10.0323, 1.7, (1.95906, 17.47)),  # 5
    (27.2238, 15.684, None),
    (0.0, 0.4, None),  # 7: stop
    (6.0131, 2.391, (1.7433, 49.33)),
    (38.1236, 0.1, None),
    (29.6621, 1.514, (1.592824, 68.63)),  # 10
    (-31.0623, 0.4, (1.72825, 28.46)),
    (5.9255, 1.201, None),
    (6.0183, 1.7, (1.497103, 81.56)),
    (-36.3049, 2.282, None),
    (-86.8863, 0.612, (1.60342, 38.03)),  # 15
    (14.0511, 1.917, None),
    (20.5003, 1.7, (1.712995, 53.87)),
    (-12.9547, 4.472, None),
    (0.0, 0.8, (1.516798, 64.2)),
    (0.0, 0.500989, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.9999947, 8.2540534e-04, 1.9192853e-05, -3.255255e-06, -1.7703457e-05, 3.3663269e-06, 1.5874259e-07, -1.8289684e-10, -2.0858117e-08, 2.9424973e-09, -1.190737e-10),
    4: (0.3066116, 8.159173e-04, -4.8462353e-04, 1.5524588e-04, -1.0848602e-04, 1.8579121e-05, 1.6117182e-06, -7.1818368e-07, -4.8246119e-08, 3.1375005e-08, -2.7909109e-09),
    8: (-0.73580828, 0.0, 2.2521377e-04, 0.0, 1.2748579e-05, 0.0, -2.6052711e-06, 0.0, 4.1531683e-07, 0.0, -2.3790421e-08),
    14: (0.0, 0.0, 1.3999361e-03, 0.0, 5.5578828e-05, 0.0, -1.3935968e-05, 0.0, 3.3717259e-06, 0.0, -2.5477049e-07),
    16: (0.0, 0.0, 5.3349439e-04, 0.0, 7.2731105e-06, 0.0, -1.2801528e-06, 0.0, 9.1122966e-08, 0.0, -2.2527272e-09),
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
