"""US9323027B2/embodiment-3: miniature camera lens, 5 elements, 1.553 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.553 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.9285, 0.6, (1.713, 53.94)),  # 1
    (2.5774, 2.3248, None),
    (-4.6463, 2.0612, (1.636, 23.89)),
    (-2.9341, 0.414, None),
    (0.0, 0.2553, None),  # 5: stop
    (-3.0128, 1.8973, (1.532, 55.86)),
    (-2.6153, 0.1, None),
    (2.612, 1.8884, (1.532, 55.86)),
    (-1.7033, 0.0977, None),
    (-1.5162, 0.3735, (1.636, 23.89)),  # 10
    (-6.2664, 1.0, None),
    (0.0, 0.7, (1.517, 64.2)),
    (0.0, 0.6058, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.6e-03, 2e-04, -1e-04, 0.0),
    4: (0.0, 2.43e-02, -4e-03, 7e-04, 0.0),
    6: (9.9406, 4.74e-02, 9.51e-02, -2.324e-01, 2.69e-01),
    7: (0.5068, -5.3e-03, -8.2e-03, 2.1e-03, -7e-04),
    8: (-1.3891, -1.7e-03, 3e-04, -8e-04, -6e-04),
    9: (-0.1709, 1.24e-02, 2.5e-03, 1.2e-03, 3e-04),
    10: (-0.3153, 1.16e-02, 9.6e-03, 2.1e-03, 6e-04),
    11: (0.0, 1.86e-02, 2.5e-03, 1.1e-03, -2e-04),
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
