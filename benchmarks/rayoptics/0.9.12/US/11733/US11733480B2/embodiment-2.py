"""US11733480B2/embodiment-2: miniature camera lens, 5 elements, 3.626 mm, f/2.05. RayOptics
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
EPD = 3.626 / 2.05
HALF_FIELD = 41.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.257, None),  # 1: stop
    (1.362, 0.586, (1.5444, 55.82)),
    (11.84, 0.049, None),
    (-18.511, 0.21, (1.661, 20.53)),
    (7.316, 0.353, None),  # 5
    (14.118, 0.22, (1.661, 20.53)),
    (4.802, 0.057, None),
    (-12.443, 1.089, (1.5444, 55.82)),
    (-1.737, 0.571, None),
    (2.685, 0.408, (1.5444, 55.82)),  # 10
    (0.942, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.407, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.31479, -1.082e-02, 4.6458e-02, -2.3598e-01, 5.5073e-01, -4.448e-01, -7.4614e-01, 1.9609e+00, -1.6105e+00, 4.3953e-01),
    3: (98.995, -1.6749e-02, 4.6465e-02, -2.9102e-01, 5.3457e-01, 1.8809e+00, -1.2482e+01, 2.6807e+01, -2.5924e+01, 9.5107e+00),
    4: (98.91, 4.8245e-02, -2.3276e-02, 3.2341e-01, -2.1027e+00, 9.0592e+00, -2.4571e+01, 3.9686e+01, -3.396e+01, 1.1816e+01),
    5: (14.566, 5.4795e-02, 9.9504e-02, -5.9744e-01, 2.3835e+00, -4.3173e+00, 4.1218e-01, 1.1954e+01, -1.7956e+01, 8.6e+00),
    6: (5.3383, -3.5665e-01, 7.8347e-01, -6.5035e+00, 3.5172e+01, -1.2769e+02, 2.9096e+02, -3.9953e+02, 3.0245e+02, -9.6915e+01),
    7: (18.538, -4.6583e-01, 8.3387e-01, -2.3629e+00, 5.3277e+00, -9.2608e+00, 1.2001e+01, -1.065e+01, 5.609e+00, -1.2732e+00),
    8: (62.686, -2.3187e-01, 5.4461e-01, -9.4336e-01, 2.0062e+00, -3.0856e+00, 2.7168e+00, -1.2906e+00, 2.8753e-01, -1.7323e-02),
    9: (-0.28646, -8.8333e-02, 1.974e-01, -1.9311e-01, 1.1962e-01, 1.2649e-02, -5.8505e-02, 3.0934e-02, -6.9115e-03, 5.8522e-04),
    10: (-40.262, -5.7152e-01, 5.3787e-01, -3.2713e-01, 1.2882e-01, -3.0152e-02, 3.6384e-03, -9.9699e-05, -2.1715e-05, 1.6582e-06),
    11: (-6.4274, -2.3514e-01, 2.0308e-01, -1.2157e-01, 5.0504e-02, -1.4666e-02, 2.8916e-03, -3.6621e-04, 2.6704e-05, -8.4676e-07),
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
