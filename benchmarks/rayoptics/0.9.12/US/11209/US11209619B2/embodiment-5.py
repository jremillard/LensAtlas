"""US11209619B2/embodiment-5: miniature camera lens, 3 elements, 2.31 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 2.31 / 2.2
HALF_FIELD = 38.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.09, None),  # 1: stop
    (1.153, 0.496, (1.5446, 56.04)),
    (11.663, 0.323, None),
    (-0.889, 0.192, (1.6614, 20.41)),
    (-1.28, 0.328, None),  # 5
    (1.084, 0.638, (1.5352, 56.12)),
    (1.323, 0.584, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.176, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.7453, 4.0842e-01, -8.9399e+00, 1.0295e+02, -6.4754e+02, 2.2604e+03, -4.1784e+03, 3.1972e+03),
    3: (-999.96, -8.8944e-01, 1.2124e+01, -1.5372e+02, 1.1126e+03, -4.7841e+03, 1.127e+04, -1.1101e+04),
    4: (0.54854, -2.7589e+00, 3.1901e+01, -2.5834e+02, 1.4282e+03, -4.4336e+03, 7.3175e+03, -5.2542e+03),
    5: (-0.16937, -1.8643e+00, 9.3025e+00, -1.0826e+01, -1.1677e+02, 7.9707e+02, -1.8339e+03, 1.4512e+03),
    6: (-9.1243, -2.7357e-01, 4.5155e-02, 3.1679e-01, -3.3337e-01, 1.1781e-01, -5.5969e-03, -3.0688e-03),
    7: (-0.86872, -4.051e-01, 1.2962e-01, 1.4289e-01, -2.4949e-01, 1.6279e-01, -5.1094e-02, 6.2502e-03),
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
