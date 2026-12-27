"""US8508648B2/example-4: miniature camera lens, 4 elements, 3.577 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.577 / 2.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.964, 0.6704, (1.5247, 56.2)),
    (10.021, 0.1307, None),
    (4.5, 0.28, (1.6142, 26)),
    (2.722, 0.5757, None),  # 5
    (-1.963, 0.4581, (1.5434, 56)),
    (-1.314, 0.1278, None),
    (2.298, 0.7101, (1.5247, 56.2)),
    (1.9, 0.5, None),
    (0.0, 0.3, (1.51633, 64.1)),  # 10
    (0.0, 1.0512, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.9918511, -1.957852e-03, -1.31448e-01, 2.195975e-01, -2.331107e-01, 0.0, 0.0, 0.0),
    3: (0.0, -2.266445e-01, -6.509532e-02, 9.652916e-03, -4.890732e-02, 0.0, 0.0, 0.0),
    4: (0.0, -3.614299e-01, -2.35831e-01, 2.731155e-01, -6.868279e-02, 0.0, 0.0, 0.0),
    5: (4.658208, -1.699714e-01, -2.806178e-01, 5.693611e-01, -6.211758e-01, 3.698189e-01, -1.158143e-01, 0.0),
    6: (-10.31219, -1.109788e-01, 8.764705e-02, -8.00096e-02, -9.543576e-02, 2.917394e-01, -2.662451e-01, 7.679792e-02),
    7: (-0.5588321, -2.68377e-01, 7.608248e-01, -1.112022e+00, 8.084299e-01, -1.272411e-01, -1.076784e-01, 3.808153e-02),
    8: (-37.81407, -1.52421e-01, 1.080195e-01, -5.165639e-02, 1.820386e-02, -4.107256e-03, 4.023927e-04, 0.0),
    9: (-6.010517, -1.571072e-01, 1.010521e-01, -5.123586e-02, 1.761692e-02, -3.912575e-03, 4.997289e-04, -2.863251e-05),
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
