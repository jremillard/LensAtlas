"""US7995293B2/example-1: camera lens, 4 elements, 2.79 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 2.79 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.77, 0.33, (1.515, 56.4)),  # 1
    (0.0, 0.3, (1.52, 62)),  # 2: stop
    (0.0, 0.07, (1.515, 56.4)),
    (1.908, 0.3, None),
    (-2.62, 0.07, (1.569, 34.7)),  # 5
    (0.0, 1.02, (1.52, 62)),
    (0.0, 0.39, (1.569, 34.7)),
    (24.629, 0.22, None),
    (0.0, 0.5, (1.507, 63.4)),
    (0.0, -0.004972, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.62302, 4.894e-02, 3.2533e+00, -2.8727e+01, 1.4281e+02, -3.485e+02, 3.4181e+02),
    4: (-0.24858, 3.0053e-01, -1.1872e+00, 1.6377e+01, -3.4224e+01, -7.5121e+01, 5.4825e+02),
    5: (5.2086, -1.2015e+00, 1.0311e+01, -9.5679e+01, 4.6605e+02, -1.2393e+03, 1.2637e+03),
    8: (50.0, -7.9958e-02, 1.9777e-02, -3.3745e-02, 1.5522e-02, -3.0347e-03, 0.0),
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
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[7:-1])
)
print(json.dumps(out))
