"""US9709778B2/example-4: wide-angle lens, 10 elements, 5.09 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 5.09 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.4972, 0.8, (1.755, 52.32)),  # 1
    (3.6666, 1.9227, None),
    (26.2067, 2.3002, (1.83481, 42.72)),
    (4.7268, 0.759, None),
    (13.8538, 1.8, (1.902, 25.1)),  # 5
    (-15.699, 0.332, None),
    (-13.6977, 1.2632, (1.58144, 40.89)),
    (6.2716, 0.4132, None),
    (8.7704, 1.5289, (1.59282, 68.63)),
    (-13.9656, 0.3, None),  # 10
    (0.0, 0.4002, None),  # 11: stop
    (-23.7612, 2.7466, (1.497, 81.61)),
    (-5.5818, 2.0, None),
    (-194.8426, 3.3238, (1.59282, 68.63)),
    (-5.8538, 0.8002, (1.91082, 35.25)),  # 15
    (-12.2478, 0.1, None),
    (20.3556, 2.4697, (1.497, 81.61)),
    (-7.1828, 0.6879, (1.91082, 35.25)),
    (-11.5155, 0.544, None),
    (0.0, 0.8704, (1.51633, 64.14)),  # 20
    (0.0, 8.6026, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.42613402, -6.2279439e-05, 9.3755264e-05, -1.8169543e-05, 1.6147164e-06),
    6: (4.6603977, -2.1506448e-04, 5.1839046e-05, -1.8751072e-05, 1.6078629e-06),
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
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))
