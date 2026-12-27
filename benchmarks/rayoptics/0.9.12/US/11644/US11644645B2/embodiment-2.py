"""US11644645B2/embodiment-2: wide-angle lens, 4 elements, 1.422 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.422 / 2.2
HALF_FIELD = 57.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.668, None),  # 1: stop
    (-4.759, 0.32, (1.5444, 55.82)),
    (2.372, 0.328, None),
    (2.64, 1.028, (1.5444, 55.82)),
    (5.273, 0.069, None),  # 5
    (0.852, 1.049, (1.5444, 55.82)),
    (-1.04, 0.03, None),
    (1.594, 0.325, (1.67, 19.39)),
    (0.591, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 10
    (0.0, 0.367, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-48.119, 1.0711e+00, -2.8963e+00, 9.3786e+00, -2.192e+01, 2.9827e+01, -9.3618e+00, -3.1826e+01, 4.3983e+01, -1.7956e+01),
    3: (9.7071, 1.5499e+00, 1.8548e+01, -6.4143e+02, 1.1215e+04, -1.1535e+05, 7.2565e+05, -2.7304e+06, 5.643e+06, -4.9123e+06),
    4: (28.298, 2.3988e-01, -1.0528e+01, 2.9615e+02, -5.0023e+03, 5.2172e+04, -3.4116e+05, 1.3554e+06, -2.9847e+06, 2.7747e+06),
    5: (27.864, -2.0034e+00, 6.3955e+00, -1.5411e+01, 3.0312e+00, 1.3251e+02, -4.8203e+02, 8.3527e+02, -7.4876e+02, 2.8217e+02),
    6: (-7.2519, -3.5664e-01, 1.4907e+00, -4.972e+00, 1.1006e+01, -1.694e+01, 1.8976e+01, -1.5167e+01, 7.5404e+00, -1.6703e+00),
    7: (-1.243, 9.8594e-01, -4.4503e+00, 1.1621e+01, -1.9838e+01, 2.0879e+01, -1.1394e+01, 1.3257e+00, 1.3804e+00, -4.3724e-01),
    8: (-17.001, -1.3612e-01, -4.0459e+00, 1.3375e+01, -2.8815e+01, 4.4466e+01, -4.457e+01, 2.6767e+01, -8.6867e+00, 1.1686e+00),
    9: (-2.9385, -8.7056e-01, 1.2393e+00, -1.3197e+00, 9.6162e-01, -3.7044e-01, 1.8284e-02, 3.888e-02, -1.3016e-02, 1.3142e-03),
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
