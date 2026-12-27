"""US9323027B2/embodiment-2: miniature camera lens, 5 elements, 1.549 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.549 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.9234, 0.6, (1.773, 49.63)),  # 1
    (2.522, 2.263, None),
    (-4.7981, 2.0967, (1.636, 23.89)),
    (-2.9259, 0.4048, None),
    (0.0, 0.246, None),  # 5: stop
    (-2.9309, 1.9436, (1.532, 55.86)),
    (-2.4897, 0.1, None),
    (2.6069, 1.8175, (1.532, 55.86)),
    (-1.7305, 0.0913, None),
    (-1.5532, 0.3713, (1.636, 23.89)),  # 10
    (-8.9034, 1.0, None),
    (0.0, 0.7, (1.517, 64.2)),
    (0.0, 0.6839, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.9e-03, 3e-04, -1e-04, 0.0),
    4: (0.0, 2.42e-02, -3.9e-03, 6e-04, 0.0),
    6: (10.2841, 5.39e-02, 8.64e-02, -1.868e-01, 2.585e-01),
    7: (0.4235, -4.5e-03, -7.8e-03, 1.5e-03, 5e-04),
    8: (-1.345, -1.6e-03, 1e-04, -7e-04, -4e-04),
    9: (-0.1493, 1.05e-02, 2.6e-03, 1.1e-03, 2e-04),
    10: (-0.3042, 1.29e-02, 8.1e-03, 1.6e-03, 4e-04),
    11: (0.0, 2e-02, 1.9e-03, 8e-04, -2e-04),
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
