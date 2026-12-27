"""US11822058B2/example-4: wide-angle lens, 6 elements, 1.65 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.65 / 2.44
HALF_FIELD = 70.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-11.5875, 0.2676, (1.544, 55.93)),  # 1
    (0.9594, 0.4499, None),
    (4.5458, 0.23, (1.671, 19.24)),
    (6.5793, 0.0529, None),
    (0.0, -0.0329, None),  # 5: stop
    (6.2951, 0.4023, (1.535, 55.69)),
    (-1.3361, 0.02, None),
    (1.5672, 0.5185, (1.544, 55.93)),
    (-1.7466, 0.1818, None),
    (-1.5182, 0.2847, (1.661, 20.37)),  # 10
    (37.9382, 0.2877, None),
    (2.3197, 0.5969, (1.535, 55.69)),
    (1.9383, 0.2, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.5749, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 5.345216e-02, -5.450862e-02, 4.242581e-02, -7.315434e-03, -6.569653e-03, 2.117053e-03, 4.470033e-04),
    2: (0.0, 9.628096e-02, 1.102575e+00, -4.526281e+00, 8.557244e+00, 9.701503e+00, -4.023139e+01, 8.669822e+00),
    3: (0.0, -7.522911e-01, -1.675847e+00, 4.159393e+00, -6.005637e+00, -1.684052e+01, 5.241655e+01, -3.265422e+00),
    4: (0.0, -5.143429e-01, -1.382062e-01, 4.747769e-01, 7.178747e+00, -3.374246e+01, 2.398595e+01, 6.22537e+01),
    6: (0.0, 3.134858e-01, 8.272075e-01, -1.042191e+00, -3.140778e+00, 4.939804e+00, 8.115706e+00, -6.968896e+00),
    7: (0.0, 8.122856e-02, -1.297804e-01, 1.915831e+00, -2.022732e+00, -2.51716e+00, -6.449434e+00, 3.033493e+01),
    8: (0.0, -5.026316e-04, 6.361957e-01, -5.699068e+00, 3.025462e+01, -8.176396e+01, 1.101365e+02, -6.07946e+01),
    9: (0.0, 1.067815e-01, -2.747749e-01, 1.884153e+00, -1.521687e-01, -5.524559e+00, 1.092904e+01, -1.07645e+01),
    10: (0.0, 2.093177e-01, 3.308405e-01, -5.857396e+00, 2.67601e+01, -6.175589e+01, 6.779831e+01, -2.917363e+01),
    11: (0.0, 2.830047e-01, 3.19604e-01, -1.481587e+00, 3.253907e+00, -5.36899e+00, 4.883275e+00, -1.711509e+00),
    12: (0.0, -4.184116e-01, 7.214858e-01, -1.288519e+00, 1.666974e+00, -1.297753e+00, 5.300873e-01, -8.654024e-02),
    13: (0.0, -3.247362e-01, 2.613062e-01, -2.295418e-01, 1.243583e-01, -3.420588e-02, 1.588775e-03, 7.266033e-04),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
