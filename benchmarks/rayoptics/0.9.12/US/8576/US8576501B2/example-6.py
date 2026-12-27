"""US8576501B2/example-6: miniature camera lens, 4 elements, 1.122 mm, f/2.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.122 / 2.79

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.723, 1.4, (1.883, 40.81)),  # 1
    (4.376, 2.824, None),
    (11.328, 1.0, (1.53048, 55.72)),
    (1.06, 1.144, None),
    (1.997, 1.87, (1.632, 23.41)),  # 5
    (-10.601, 0.479, None),
    (0.0, 0.881, None),  # 7: stop
    (3.921, 1.973, (1.53048, 55.72)),
    (-1.761, 1.024, None),
    (0.0, 0.5, (1.564, 47)),  # 10
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-29.612, -2.035e-03, -1.6746e-04, 7.2034e-06, 1.3033e-06, -7.3695e-08),
    4: (-3.0, 1.1433e-01, -4.2316e-02, 5.118e-03, 4.1021e-04, -1.0701e-04),
    5: (-1.0, -3.0906e-03, -3.3491e-03, -2.9631e-03, 1.8309e-03, -3.3866e-04),
    6: (-1.0, 1.687e-02, -1.1841e-03, 4.9275e-03, -5.8262e-03, 1.7245e-03),
    8: (-1.0, -3.2047e-02, 2.2974e-02, -1.072e-02, 2.7148e-03, -3.1166e-04),
    9: (1.0, -2.4097e-03, 1.8993e-03, 1.5419e-03, -3.7264e-04, 9.0955e-06),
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
)
print(json.dumps(out))
