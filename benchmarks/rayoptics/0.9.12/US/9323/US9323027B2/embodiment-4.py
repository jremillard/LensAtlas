"""US9323027B2/embodiment-4: miniature camera lens, 5 elements, 1.529 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.529 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.0899, 0.6, (1.713, 53.94)),  # 1
    (2.4305, 2.1685, None),
    (-4.5965, 2.2057, (1.636, 23.89)),
    (-2.9415, 0.3934, None),
    (0.0, 0.2347, None),  # 5: stop
    (-2.9046, 1.9551, (1.532, 55.86)),
    (-2.5795, 0.1, None),
    (2.5648, 1.7976, (1.532, 55.86)),
    (-1.685, 0.0953, None),
    (-1.5036, 0.3548, (1.636, 23.89)),  # 10
    (-7.1204, 1.0, None),
    (0.0, 0.7, (1.517, 64.2)),
    (0.0, 0.7121, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.8e-03, 2e-04, -1e-04, 0.0),
    4: (0.0, 2.43e-02, -3.9e-03, 7e-04, 0.0),
    6: (9.5223, 4.99e-02, 1.07e-01, -2.902e-01, 3.552e-01),
    7: (0.4865, -5.2e-03, -8e-03, 2.4e-03, -5e-04),
    8: (-1.2582, -9e-04, 7e-04, -8e-04, -7e-04),
    9: (-0.1697, 1.26e-02, 2.7e-03, 1.2e-03, 3e-04),
    10: (-0.3253, 1.13e-02, 9.7e-03, 2.2e-03, 6e-04),
    11: (0.0, 1.87e-02, 3.1e-03, 1.2e-03, -2e-04),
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
print(json.dumps(out))
