"""US7239456B2/example-6: wide-angle lens, 18 elements, 9.6 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 9.6 / 2.89

ROWS = [  # radius (0 is flat), thickness, index
    (62.4243, 3.0, 1.834807),  # 1
    (36.0, 8.5125, None),
    (88.9172, 5.9757, 1.60342),
    (-1035.1271, 0.2, None),
    (55.6701, 2.0, 1.834807),  # 5
    (24.4921, 0.03, 1.55389),
    (16.0, 3.0, None),
    (31.6577, 1.8, 1.804),
    (13.9993, 4.6833, None),
    (27.9422, 0.03, 1.55389),  # 10
    (30.0568, 1.8, 1.804),
    (21.3769, 2.0484, None),
    (83.3011, 7.9, 1.834807),
    (13.6672, 7.2189, 1.581439),
    (-23.8796, 1.0, None),  # 15
    (-51.531, 7.5482, 1.834807),
    (11.7021, 2.8501, 1.688931),
    (-511.4076, 2.5, None),
    (0.0, 2.5, None),  # 19: stop
    (49.3837, 3.8308, 1.698947),  # 20
    (-11.5535, 5.4132, 1.834807),
    (45.169, 1.0, None),
    (21.9416, 4.3577, 1.583126),
    (-23.4144, 3.66092, None),
    (931.0004, 1.2, 1.800999),  # 25
    (16.5951, 6.8029, 1.49782),
    (-20.8577, 1.0, None),
    (129.9447, 5.6592, 1.49782),
    (-16.0099, 1.2, 1.800999),
    (-35.6169, 39.499895, None),  # 30
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    7: (-0.4001, -2.7406e-04, -6.3204e-05, -7.7218e-07, 2.6957e-07, 0.0, -1.08e-09, 0.0, 2.3419e-12, 0.0, -4.9029e-16),
    10: (-98.0, 1.2351e-03, -1.7517e-05, -4.85e-06, 1.046e-07, 0.0, 7.1238e-10, 0.0, 1.2855e-11, 0.0, -2.5861e-14),
    23: (-0.5238, -6.2611e-05, -6.7244e-06, -4.1881e-07, -9.8355e-08, 0.0, 1.5649e-09, 0.0, -1.2689e-11, 0.0, 3.6962e-14),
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
    sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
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
