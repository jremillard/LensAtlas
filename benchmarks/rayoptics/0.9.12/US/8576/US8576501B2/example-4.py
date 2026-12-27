"""US8576501B2/example-4: miniature camera lens, 4 elements, 0.753 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.753 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.999, 1.1, (1.883, 40.81)),  # 1
    (3.837, 2.69, None),
    (29.399, 1.0, (1.53048, 55.72)),
    (1.016, 0.799, None),
    (1.962, 1.747, (1.632, 23.41)),  # 5
    (-5.019, 0.64, None),
    (0.0, 0.478, None),  # 7: stop
    (4.008, 1.461, (1.53048, 55.72)),
    (-1.098, 0.565, None),
    (0.0, 0.5, (1.5168, 47)),  # 10
    (0.0, 0.52, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-30.0, -5.4043e-03, 4.0794e-05, 5.0085e-05, -3.0399e-06, 0.0),
    4: (-2.0788, 2.474e-01, -1.7754e-01, 5.7603e-02, -6.9424e-03, 0.0),
    5: (0.0, 5.5106e-02, -6.3595e-02, 2.4535e-02, -3.6937e-03, 0.0),
    6: (0.0, 4.9789e-02, -3.3464e-02, 2.1739e-02, -9.4383e-03, 1.9006e-03),
    8: (0.0, -1.2333e-01, 1.7672e-01, -2.1232e-01, 8.5862e-02, 0.0),
    9: (-2.0, -7.5634e-02, 5.8591e-02, -2.2662e-02, 1.3248e-03, 0.0),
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
