"""US7079325B2/example-2: camera lens, 8 elements, 1 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.024, 0.275, (1.7725, 49.77)),  # 1
    (1.575, 0.649, None),
    (0.0, 1.788, (1.84666, 23.82)),
    (0.0, 0.328, None),
    (-2.581, 0.22, (1.7545, 51.57)),  # 5
    (2.179, 0.515, (1.8266, 41.7)),
    (-3.195, 3.543, None),
    (0.0, 0.028, None),  # 8: stop
    (1.691, 0.346, (1.59823, 36.07)),
    (8.006, 0.464, None),  # 10
    (-6.017, 0.22, (1.84666, 23.82)),
    (2.628, 0.028, None),
    (2.638, 0.585, (1.522, 52.2)),
    (-2.06, 0.731, None),
    (-2.445, 0.22, (1.84666, 23.82)),  # 15
    (-3.708, 0.028, None),
    (5.452, 0.435, (1.522, 52.2)),
    (-3.339, 1.912, None),
    (0.0, 0.413, (1.5168, 64.2)),
    (0.0, 0.138, None),  # 20
    (0.0, 0.165, (1.5168, 64.2)),
    (0.0, 0.138, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.093e-01, -5.021e-02, 1.349e-02, -1.618e-03),
    2: (0.0, 1.206e-01, -1.066e-03, -1.712e-02, 5.968e-03),
    13: (0.0, -5.518e-02, -2.038e-03, -6.326e-03, 0.0),
    14: (0.0, 1.009e-03, 3.363e-03, -9.061e-03, 0.0),
    17: (0.0, -1.929e-02, 2.799e-02, -4.509e-02, 0.0),
    18: (0.0, -1.612e-02, 2.6e-02, -3.984e-02, 0.0),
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
