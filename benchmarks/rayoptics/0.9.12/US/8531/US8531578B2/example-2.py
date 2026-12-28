"""US8531578B2/example-2: wide-angle lens, 4 elements, 0.753 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.753 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.266, 1.198, (1.83481, 42.72)),  # 1
    (3.882, 2.547, None),
    (2.69, 1.0, (1.53048, 55.72)),
    (0.694, 0.859, None),
    (1.967, 1.745, (1.6355, 23.89)),  # 5
    (-6.055, 0.671, None),
    (0.0, 0.547, None),  # 7: stop
    (3.184, 1.433, (1.58913, 61.24)),
    (-1.177, 0.9, None),
    (0.0, 0.5, (1.5168, 64.2)),  # 10
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-30.0, -1.3478e-02, 1.3586e-03, -5.5396e-05, 4.5377e-07, 0.0),
    4: (-1.0, -1.4175e-02, -8.883e-02, 3.8392e-02, -5.0309e-03, 0.0),
    5: (0.0, 5.6194e-02, -6.4821e-02, 2.4513e-02, -3.5021e-03, 0.0),
    6: (0.0, 3.2029e-02, -6.3523e-03, 1.7772e-03, -1.4859e-03, 5.7499e-04),
    9: (-2.0, -2.3177e-02, 9.0449e-02, -4.593e-02, 8.6151e-03, 0.0),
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
