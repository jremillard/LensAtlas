"""US11442245B2/example-5: camera lens, 8 elements, 48.84 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 48.84 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.38, 1.41, (1.6398, 34.47)),  # 1
    (22.209, 2.7, (1.883, 39.22)),
    (50.0, 2.88, None),
    (0.0, 6.5, None),  # 4: stop
    (36.947, 3.0, (1.6935, 53.18)),  # 5
    (-129.708, 2.26, None),
    (-16.214, 1.01, (1.6727, 32.17)),
    (23.0, 5.29, (1.8707, 40.73)),
    (-21.05, 4.0, None),
    (-10.401, 2.0, (1.6935, 53.18)),  # 10
    (-13.669, 5.82, None),
    (-32.148, 2.0, (1.7552, 27.53)),
    (553.528, 3.0, None),
    (212.375, 6.0, (1.95375, 32.32)),
    (-57.809, 19.16, None),  # 15
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.071287, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    5: (0.0, -4.3707505e-05, -4.3306735e-07, -5.5804768e-07, -8.0027824e-09, 3.5902068e-09, 4.4711695e-10, -1.7573484e-10, -2.5563945e-11, -3.6936627e-12, -4.6614703e-14, 9.017714e-14, 1.6499968e-14, 2.541929e-16, 1.7267336e-16, 2.782504e-16, -1.0653375e-16, 8.2140895e-18),
    6: (0.0, -9.6105123e-05, 1.9212569e-06, -8.5668678e-07, -1.6013757e-08, -8.3227814e-10, 4.7908619e-10, -3.4660063e-11, -5.9538971e-12, -1.1696405e-12, -1.0452064e-13, -1.021185e-15, 1.1638832e-15, 1.5197303e-16, -3.171237e-17, -1.3611014e-19, 6.4080645e-18, -7.8166583e-19),
    10: (0.0, 1.4797454e-04, 8.8452449e-06, 4.9701757e-09, 9.1392512e-08, 7.0553411e-09, -1.1594046e-10, -7.3299775e-11, -6.8559264e-12, -2.1649008e-13, 3.6418769e-14, 7.6341071e-15, 6.9040638e-16, 2.6917744e-17, -3.5561484e-18, -8.5525038e-19, -5.7118302e-20, 1.1737306e-20),
    11: (0.0, 1.6916886e-04, -7.7675551e-06, 2.3112837e-06, -1.6391478e-08, -8.2732702e-09, -2.9022246e-10, 2.5620674e-11, 3.539489e-12, 1.640934e-13, -1.4416768e-14, -3.2603129e-15, -2.9423023e-16, -6.7143418e-18, 2.1405181e-18, 4.075147e-19, 2.7056396e-20, -4.3530299e-21),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))
