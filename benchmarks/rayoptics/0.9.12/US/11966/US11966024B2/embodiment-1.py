"""US11966024B2/embodiment-1: miniature camera lens, 5 elements, 3.197 mm, f/2.04. RayOptics
0.9.12.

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
EPD = 3.197 / 2.04
HALF_FIELD = 38.94

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.057, None),  # 1: stop
    (1.314, 0.523, (1.5438, 56.03)),
    (8.242, 0.076, None),
    (9.117, 0.2, (1.661, 20.53)),
    (2.639, 0.322, None),  # 5
    (2.879, 0.243, (1.5438, 56.03)),
    (2.337, 0.263, None),
    (-3.093, 0.689, (1.5346, 55.69)),
    (-0.753, 0.04, None),
    (1.385, 0.263, (1.5346, 55.69)),  # 10
    (0.572, 0.391, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.83, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.22129, -3.7469e-04, 1.1624e-01, -1.2059e+00, 7.2782e+00, -2.8524e+01, 6.9771e+01, -1.0369e+02, 8.4789e+01, -2.9437e+01),
    3: (67.296, -1.4505e-01, -2.8797e-02, 3.4186e+00, -2.3686e+01, 7.9406e+01, -1.5742e+02, 1.8338e+02, -1.1458e+02, 2.9206e+01),
    4: (65.647, -1.3187e-01, 1.0597e-01, 5.3117e+00, -3.5391e+01, 1.1382e+02, -2.1243e+02, 2.2817e+02, -1.2596e+02, 2.5936e+01),
    5: (8.7852, -1.7767e-01, 1.5509e+00, -1.1157e+01, 6.8562e+01, -2.8222e+02, 7.2728e+02, -1.1287e+03, 9.6496e+02, -3.4924e+02),
    6: (-49.239, -3.2941e-01, 1.1212e+00, -1.0704e+01, 6.1662e+01, -2.209e+02, 4.8369e+02, -6.3367e+02, 4.5637e+02, -1.3878e+02),
    7: (-37.226, -1.3354e-01, -1.4495e-01, -4.851e-01, 4.3776e+00, -1.2754e+01, 1.8911e+01, -1.5882e+01, 7.1906e+00, -1.3107e+00),
    8: (6.7175, 8.9788e-02, -1.3749e+00, 7.1454e+00, -2.8813e+01, 7.5452e+01, -1.1811e+02, 1.0713e+02, -5.2068e+01, 1.0505e+01),
    9: (-1.528, 4.2162e-01, -2.0398e+00, 4.7439e+00, -7.6194e+00, 8.1482e+00, -5.2647e+00, 1.9193e+00, -3.5591e-01, 2.5425e-02),
    10: (-18.841, -4.0468e-01, -4.3964e-01, 1.6376e+00, -1.9039e+00, 1.2033e+00, -4.5247e-01, 1.0111e-01, -1.2411e-02, 6.4476e-04),
    11: (-4.0787, -5.3695e-01, 6.0393e-01, -5.1942e-01, 3.3998e-01, -1.6576e-01, 5.6585e-02, -1.2576e-02, 1.6241e-03, -9.1927e-05),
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
