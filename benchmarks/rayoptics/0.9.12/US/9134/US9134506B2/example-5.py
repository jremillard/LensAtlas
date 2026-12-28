"""US9134506B2/example-5: miniature camera lens, 5 elements, 3.19 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.19 / 2.5
HALF_FIELD = 42.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.14, None),  # 1: stop
    (1.268, 0.449, (1.544, 55.6)),
    (-6.854, 0.057, None),
    (-2.63, 0.249, (1.638, 23.3)),
    (-116.817, 0.179, None),  # 5
    (6.204, 0.35, (1.535, 56.1)),
    (4.962, 0.267, None),
    (-2.044, 0.394, (1.544, 55.6)),
    (-0.864, 0.422, None),
    (-3.708, 0.253, (1.525, 56)),  # 10
    (1.228, 0.2, None),
    (0.0, 0.1, (1.517, 64.2)),
    (0.0, 0.621, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.152, 3.501e-03, -1.634e-01, -2.811e-01, -3.914e-01, 0.0, 0.0, 0.0),
    3: (0.0, -1.286e-01, -5.334e-02, 1.076e-01, -1.282e+00, 1.649e+00, 0.0, 0.0),
    4: (0.0, 3.21e-01, 3.858e-01, -3.596e-01, -1.138e+00, 3.001e+00, 0.0, 0.0),
    5: (0.0, 3.452e-01, 3.284e-01, -4.639e-01, 2.984e-01, 1.845e+00, -2.935e+00, 0.0),
    6: (0.0, -3.907e-01, 1.093e-01, 1.397e-02, -2.988e-01, 9.038e-01, 1.39e+00, -5.985e+00),
    7: (-0.7049, -1.959e-01, -1.69e-01, 4.515e-02, -8.626e-02, 8.308e-02, 9.941e-02, -6.472e-02),
    8: (-15.43, 1.193e-01, -1.676e-01, -1.222e-01, 9.159e-03, -4.53e-02, 2.323e-02, 0.0),
    9: (-3.578, 8.147e-03, 1.584e-01, -1.794e-01, 8.399e-02, -1.299e-02, -1.241e-03, 0.0),
    10: (0.0, -2.145e-01, 7.398e-02, 4.527e-04, 1.37e-04, -3.469e-04, -9.85e-05, 0.0),
    11: (-12.67, -1.835e-01, 9.032e-02, -2.976e-02, 4.709e-03, -3.381e-04, 3.175e-05, -1.132e-05),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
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


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
