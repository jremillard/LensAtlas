"""US8531578B2/example-18: miniature camera lens, 4 elements, 0.855 mm, f/2.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.855 / 2.79

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.904, 1.4, (1.883, 40.81)),  # 1
    (4.45, 2.69, None),
    (-93.715, 1.0, (1.53048, 55.72)),
    (1.037, 1.06, None),
    (2.407, 1.433, (2.0017, 20.64)),  # 5
    (150.42, 0.643, None),
    (0.0, 0.539, None),  # 7: stop
    (2.865, 1.747, (1.53048, 55.72)),
    (-1.239, 0.5, None),
    (0.0, 0.5, (1.5168, 64.2)),  # 10
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-5.0, 7.2028e-05, -4.7541e-05, -4.9807e-06, 1.0917e-06, -4.1925e-08),
    4: (-2.6295, 1.6884e-01, -9.2907e-02, 2.4144e-02, -1.467e-03, -2.3485e-04),
    5: (0.0, -6.6165e-03, -8.9634e-03, 1.1261e-03, 1.8961e-03, -5.1884e-04),
    6: (0.0, -6.075e-03, -4.9882e-04, 1.9403e-02, -1.4315e-02, 2.7769e-03),
    8: (0.0, -9.7847e-02, 1.3276e-01, -1.0979e-01, 4.5566e-02, -7.8168e-03),
    9: (-2.0, -9.815e-03, -9.7246e-03, 2.4119e-02, -9.2684e-03, 1.0023e-03),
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
