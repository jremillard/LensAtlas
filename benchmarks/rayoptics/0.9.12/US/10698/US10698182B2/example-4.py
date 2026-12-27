"""US10698182B2/example-4: camera lens, 10 elements, 18.483 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 18.483 / 2.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.42471, 1.0, (1.59989, 63.47)),  # 1
    (11.49413, 4.78, None),
    (93.17708, 2.1, (1.5168, 64.2)),
    (1000.68471, 3.1, None),
    (-74.7832, 1.51, (1.61752, 33.82)),  # 5
    (12.95945, 4.0, (1.883, 39.22)),
    (-41.66577, 4.1, None),
    (0.0, 5.4, None),  # 8: stop
    (-16.00289, 2.085, (1.84887, 40.12)),
    (-19.36242, 0.797, None),  # 10
    (0.0, 4.417, (1.72935, 55.03)),
    (-11.20607, 0.78, (1.70001, 30)),
    (-103.67252, 3.5, (1.83481, 42.74)),
    (-14.22663, 2.0, None),
    (147.60498, 0.54, (1.69895, 30.13)),  # 15
    (20.45482, 6.148, None),
    (118.18665, 2.5, (1.5168, 64.2)),
    (0.0, 11.012, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.003, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, 8.2174202e-04, -9.2161559e-04, 5.1042582e-04, -1.2519104e-04, 2.193108e-06, 5.4196751e-06, -8.4148016e-07, -6.5655265e-08, 2.4948952e-08, -5.8216699e-10, -3.0871239e-10, 1.9774094e-11, 1.7121618e-12, -1.5725514e-13, -3.3126918e-15, 4.0595835e-16, 0.0, 0.0),
    4: (0.0, -5.2686881e-19, -2.3260504e-04, 2.2113295e-04, -7.2523698e-05, 4.4137755e-06, 3.1106724e-06, -6.4844546e-07, -2.8208521e-08, 1.8918889e-08, -7.7178543e-10, -2.4276274e-10, 1.9636955e-11, 1.3827422e-12, -1.5701375e-13, -2.5363047e-15, 4.1450056e-16, 0.0, 0.0),
    9: (0.0, 2.5097885e-05, 1.1218493e-04, -4.6760138e-05, 3.6031913e-05, -4.141355e-06, -2.7810216e-06, 6.8381498e-07, 1.1076964e-07, -4.8176202e-08, -9.0156038e-10, 1.8860139e-09, -9.6055485e-11, -4.0214853e-11, 2.5143886e-12, 5.1199341e-13, 5.5881798e-14, -2.4768068e-14, 1.5911345e-15),
    10: (0.0, 3.5069803e-04, 9.2599229e-06, 1.8871826e-05, 3.8051408e-05, -9.9827729e-06, -2.5784723e-06, 1.2392265e-06, 5.4863502e-08, -7.6241831e-08, 2.8349191e-09, 2.6411259e-09, -2.0925451e-10, -5.2977436e-11, 5.5946976e-12, 5.6269985e-13, -6.8949394e-14, -2.6493877e-15, 3.5100822e-16),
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))
