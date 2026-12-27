"""US10698182B2/example-2: camera lens, 10 elements, 16.535 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 16.535 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (43.78982, 1.0, (1.70055, 59.12)),  # 1
    (11.49413, 4.78, None),
    (87.99133, 1.8, (1.5168, 64.2)),
    (127.44784, 3.1, None),
    (-83.33958, 1.51, (1.60916, 34.71)),  # 5
    (14.18537, 4.0, (1.883, 39.22)),
    (-40.84292, 4.1, None),
    (0.0, 5.4, None),  # 8: stop
    (-16.86724, 2.98, (1.84887, 40.12)),
    (-16.80647, 0.2, None),  # 10
    (0.0, 5.205, (1.72273, 55.36)),
    (-10.12451, 0.78, (1.7, 30)),
    (-66.2509, 3.5, (1.83481, 42.74)),
    (-13.90867, 2.0, None),
    (-137.12463, 0.54, (1.69895, 30.13)),  # 15
    (22.19462, 5.0, None),
    (87.86217, 2.5, (1.5168, 64.2)),
    (0.0, 11.013, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.002, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, 9.8871022e-04, -9.5551385e-04, 3.1248174e-04, 6.6829288e-05, -8.5537748e-05, 2.9274892e-05, -5.000382e-06, 4.1505483e-07, -1.3105099e-08, 2.0750824e-09, -7.1716391e-10, 1.1257522e-10, -1.2463349e-11, 1.1077022e-12, -6.3812678e-14, 1.6058146e-15, 0.0, 0.0),
    4: (0.0, -2.3784826e-04, 3.4257084e-04, -3.4974885e-04, 2.1963713e-04, -8.0476123e-05, 1.6618873e-05, -1.482594e-06, -9.29208e-08, 3.6685658e-08, -4.466212e-09, 6.2561634e-10, -9.9018811e-11, 7.441052e-12, 2.041504e-13, -6.8044841e-14, 3.734665e-15, -6.0110209e-17, 0.0),
    9: (0.0, 2.5097885e-05, 4.5549795e-05, -4.8449937e-05, 3.4250144e-05, -3.6988438e-06, -2.633435e-06, 6.7543381e-07, 1.0648255e-07, -4.8339513e-08, -9.6627502e-10, 1.8960518e-09, -9.1660799e-11, -3.9885673e-11, 2.5145545e-12, 4.9531773e-13, 5.3982902e-14, -2.4971403e-14, 1.6664748e-15),
    10: (0.0, 3.5069803e-04, -3.9844793e-05, 8.7805952e-06, 4.0679517e-05, -1.0053255e-05, -2.6096402e-06, 1.2390054e-06, 5.5474886e-08, -7.5807701e-08, 2.8083332e-09, 2.6346605e-09, -2.1010527e-10, -5.304461e-11, 5.6145882e-12, 5.6478238e-13, -6.84445e-14, -2.6133314e-15, 3.3329928e-16),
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
