"""US10816759B2/example-4: camera lens, 6 elements, 6.49 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.49 / 1.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (29.7901, 1.0001, (1.651, 56.24)),  # 1
    (4.7612, 2.1449, None),
    (-35.5377, 3.8675, (1.80625, 40.91)),
    (-8.3501, 0.2, None),
    (0.0, 1.9688, None),  # 5: stop
    (-19.3711, 1.1, (1.92286, 18.9)),
    (80.5171, 0.2001, None),
    (-93.4276, 2.7476, (1.755, 52.32)),
    (-8.6961, 0.2136, None),
    (7.4861, 3.4876, (1.6993, 51.11)),  # 10
    (-43.0083, 1.0, None),
    (-12.5249, 1.0001, (1.90682, 21.17)),
    (184.5917, 0.3, None),
    (0.0, 0.7, (1.5168, 64.2)),
    (0.0, 1.65, None),  # 15
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 3.5223, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A10
    3: (-10.83224, -1.4777353e-03, -1.2658246e-04, 2.3599678e-05, -8.9051993e-06, -7.6271113e-07, 1.8142933e-08, 6.7912799e-09),
    4: (-8.4617116, -2.1156093e-03, -1.1039353e-04, 1.1268072e-04, -6.4034224e-06, -2.7950447e-06, 1.9333518e-07, 2.9289308e-08),
    10: (-0.46666247, 5.0960892e-04, -3.4819925e-05, 2.29058e-05, 6.6641966e-06, -1.1846613e-06, -5.0135148e-08, 2.0820502e-08),
    11: (2.9815937, -8.4889939e-04, 1.8051915e-04, -4.3570358e-05, -2.2118771e-05, 1.6768231e-05, -6.0094406e-07, -6.5083104e-07),
    12: (8.9999923, -1.5080767e-03, -5.9796704e-05, 4.6374258e-05, 1.0736519e-05, -4.9200041e-06, -8.2700168e-07, 1.1856753e-07),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
