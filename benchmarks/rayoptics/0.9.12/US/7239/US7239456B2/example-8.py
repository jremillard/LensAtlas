"""US7239456B2/example-8: wide-angle lens, 19 elements, 9.567 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 9.567 / 2.9

ROWS = [  # radius (0 is flat), thickness, index
    (60.2661, 3.0, 1.834807),  # 1
    (36.0, 8.8, None),
    (83.8526, 6.1778, 1.60342),
    (-1743.6769, 0.2, None),
    (62.2757, 2.0, 1.834807),  # 5
    (24.7178, 0.03, 1.55389),
    (16.0, 3.0, None),
    (32.008, 1.8, 1.804),
    (14.4893, 4.5658, None),
    (28.5432, 0.03, 1.55389),  # 10
    (30.0496, 1.8, 1.804),
    (19.912, 2.3084, None),
    (85.2909, 7.9, 1.834807),
    (14.3748, 7.771, 1.581439),
    (-29.9543, 1.0, None),  # 15
    (-124.002, 7.9, 1.834807),
    (10.4109, 2.9009, 1.688931),
    (107.6002, 2.5, None),
    (0.0, 2.5, None),  # 19: stop
    (25.4917, 4.2387, 1.698947),  # 20
    (-13.1233, 2.9254, 1.834807),
    (30.346, 1.0, None),
    (18.6462, 0.1, 1.55389),
    (18.7816, 3.9274, 1.58313),
    (-34.166, 2.59195, None),  # 25
    (-146.3255, 1.2, 1.800999),
    (21.8526, 5.9159, 1.49782),
    (-17.9639, 0.2, None),
    (94.0076, 7.1721, 1.49782),
    (-11.2149, 1.2, 1.800999),  # 30
    (-26.0232, 39.462001, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    7: (-0.4154, -3.3743e-04, -5.5904e-05, -9.1178e-07, 2.5516e-07, 0.0, -1.0582e-09, 0.0, 2.5841e-12, 0.0, -1.1711e-15),
    10: (-98.0, 1.0204e-03, 1.8608e-05, -6.8053e-06, 1.0391e-07, 0.0, 1.5151e-09, 0.0, 7.5178e-12, 0.0, -1.8108e-14),
    23: (-0.1389, -6.243e-05, -4.5806e-06, -8.1856e-07, -6.5984e-08, 0.0, 1.9593e-09, 0.0, -2.1539e-11, 0.0, 7.6069e-14),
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
