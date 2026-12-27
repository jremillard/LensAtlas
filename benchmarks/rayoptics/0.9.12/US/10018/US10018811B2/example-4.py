"""US10018811B2/example-4: camera lens, 13 elements, 16.49 mm, f/1.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 16.49 / 1.47

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (35.563, 2.0, (1.84666, 23.78)),  # 1
    (18.9136, 5.5606, None),
    (636.6799, 1.6, (1.58313, 59.46)),
    (33.2533, 8.8632, None),
    (-38.3424, 1.3991, (1.48749, 70.24)),  # 5
    (36.8284, 1.8772, None),
    (89.7884, 5.308, (2.001, 29.13)),
    (-48.8233, 1.187, (1.58144, 40.75)),
    (-95.3867, 0.1471, None),
    (28.0762, 4.6541, (1.90043, 37.37)),  # 10
    (107.3058, 5.5739, None),
    (18.4955, 3.9203, (1.83481, 42.72)),
    (83.8974, 0.1437, None),
    (30.5444, 1.3318, (1.95906, 17.47)),
    (13.2618, 4.1127, None),  # 15
    (0.0, 3.9025, None),  # 16: stop
    (-12.2986, 1.199, (1.80357, 40.31)),
    (-12.8588, 1.5878, None),
    (-32.4338, 5.406, (1.59282, 68.62)),
    (-9.0368, 1.1979, (1.7495, 35.33)),  # 20
    (-15.5948, 0.1459, None),
    (-132.9824, 5.4999, (1.497, 81.61)),
    (-16.207, 1.0, None),
    (132.1255, 1.3, (1.58144, 40.75)),
    (55.4049, 13.9563, None),  # 25
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.8264, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-1.0, 1.7185324e-04, 8.5088313e-05, 2.7584154e-05, -3.0535569e-06, -4.6577588e-07, 7.6790964e-08, 8.5063897e-10, -6.9684324e-10, 2.4155061e-11, 2.7529595e-12, -1.8939529e-13, -3.5875975e-15, 5.6369879e-16, -4.9327844e-18, -7.0093132e-19, 1.5218109e-20, 2.367447e-22, -6.5030093e-24),
    4: (-1.0, -9.2987188e-06, 2.7497355e-04, -6.286118e-05, 1.8578344e-05, -2.1403895e-06, -2.0310628e-07, 6.6603996e-08, -2.9795022e-09, -5.4237572e-10, 6.0538096e-11, 5.8451574e-13, -3.6116882e-13, 1.1562052e-14, 8.4292125e-16, -5.6240946e-17, -8.2243948e-20, 7.603774e-20, -1.5367675e-21),
    17: (-1.0, 1.7644116e-04, -4.4650933e-04, 4.7488815e-04, -2.8001088e-04, 9.440915e-05, -1.2826113e-05, -2.5461233e-06, 1.4687057e-06, -2.2899707e-07, -1.0780913e-08, 9.0512702e-09, -1.0268164e-09, -5.8888055e-11, 2.2584803e-11, -1.3357666e-12, -9.3391445e-14, 1.4187129e-14, -4.7644555e-16),
    18: (-1.0, -1.6114309e-05, 2.1627984e-04, -1.522956e-04, 5.5235436e-05, 1.5864776e-05, -1.7259108e-05, 4.2461759e-06, 2.241559e-07, -2.831673e-07, 3.6545621e-08, 4.2072446e-09, -1.3627436e-09, 4.6619849e-11, 1.6165451e-11, -1.6383709e-12, -2.7804914e-14, 1.0262065e-14, -3.8279209e-16),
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
