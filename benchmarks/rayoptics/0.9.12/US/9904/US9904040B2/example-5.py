"""US9904040B2/example-5: telephoto lens, 11 elements, 87.284 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 87.284 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (256.04217, 3.0, (1.51742, 52.43)),  # 1
    (-416.45669, 1.22, None),
    (56.55825, 7.0, (1.497, 81.54)),
    (-246.42222, 0.1, None),
    (49.87626, 6.81, (1.603, 65.44)),  # 5
    (-117.49447, 4.0, (1.834, 37.16)),
    (63.73847, 8.0, None),
    (0.0, 5.0, None),  # 8: stop
    (-95.63732, 3.01, (2.00272, 19.32)),
    (-67.1906, 1.65, (1.53775, 74.7)),  # 10
    (36.59838, 17.0, None),
    (-98.28826, 2.75, (1.55332, 71.68)),
    (-75.0, 3.0, None),
    (89.66312, 8.01, (1.6968, 55.53)),
    (-33.71288, 1.41, (1.59551, 39.24)),  # 15
    (26.05104, 8.5, (1.755, 52.32)),
    (-84.47282, 4.258, None),
    (-27.4998, 2.0, (1.51633, 64.14)),
    (-77.73467, 26.039, None),
    (0.0, 2.85, (1.51633, 64.14)),  # 20
    (0.0, 2.0074, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    12: (0.0, -1.1422608e-05, 9.7469924e-06, 2.4521799e-07, 1.3221296e-09, -8.6693458e-10, -1.0747008e-10, -7.8994198e-12, -3.631976e-13, -5.9314083e-15, 1.1758217e-15, 1.4712149e-16, 1.0835327e-17, 2.617446e-19, -2.6169408e-20, -4.8675474e-21, -4.2571379e-22, -1.1512165e-23, 2.6949871e-24),
    13: (0.0, -1.1351787e-05, 3.9502577e-06, 3.4171182e-07, -6.0449277e-09, -1.6641184e-09, -1.0934156e-10, -3.762068e-12, 1.914771e-15, 5.0499868e-15, 3.7424058e-16, 3.7242945e-18, -2.0585811e-18, -2.9476744e-19, -1.1098269e-20, 5.0994173e-22, 9.2017809e-23, 3.646474e-24, -4.1095806e-25),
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))
