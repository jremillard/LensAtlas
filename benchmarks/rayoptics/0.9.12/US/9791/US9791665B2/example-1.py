"""US9791665B2/example-1: camera lens, 9 elements, 16.439 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 16.439 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.39198, 1.4, (1.58913, 61.13)),  # 1
    (15.90897, 6.0, None),
    (23.52931, 1.5, (1.51633, 64.06)),
    (11.9, 19.063, None),
    (29.26297, 2.677, (1.92286, 20.88)),  # 5
    (66.29971, 1.0, None),
    (38.76689, 4.5, (1.437, 95.1)),
    (-38.76689, 2.0, None),
    (0.0, 5.284, None),  # 9: stop
    (-21.45554, 1.31, (1.72825, 28.46)),  # 10
    (21.45554, 6.5, (1.437, 95.1)),
    (-21.45554, 0.15, None),
    (24.69621, 3.7, (1.437, 95.1)),
    (0.0, 0.19, None),
    (85.61695, 4.0, (1.6935, 53.18)),  # 15
    (-28.58745, 1.0, None),
    (33.60766, 1.2, (1.48749, 70.44)),
    (15.86058, 22.567, None),
    (0.0, 2.5, (1.5168, 64.2)),
    (0.0, 2.994, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (0.0, 7.2499585e-05, -5.2247782e-07, 7.5827736e-10, 2.9424859e-11, -1.2641359e-13, -6.4168218e-16, -9.9236488e-19, 6.4223843e-20, -2.2366638e-22),
    4: (0.0, 3.9500628e-05, -7.1471212e-07, 4.4775307e-09, -3.4821755e-10, 8.9449453e-12, -9.7562072e-14, 3.5641856e-16, 1.0126022e-18, -7.8646768e-21),
    15: (0.0, -4.4454184e-05, -2.1645349e-07, 9.0651536e-09, -6.1076738e-10, 1.9547294e-11, -3.6065082e-13, 3.8208114e-15, -2.1646228e-17, 5.0478904e-20),
    16: (0.0, -9.1899597e-06, -3.0060319e-07, 5.255671e-09, -1.1575165e-10, 9.0109921e-13, -6.0438657e-16, -7.2238154e-18, -3.2135033e-19, 1.9706116e-21),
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[17:-1])
)
print(json.dumps(out))
