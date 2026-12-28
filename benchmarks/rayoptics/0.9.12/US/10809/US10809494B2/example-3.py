"""US10809494B2/example-3: miniature camera lens, 5 elements, 5.72 mm, f/2.23. RayOptics 0.9.12.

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
EPD = 5.72 / 2.23
HALF_FIELD = 21.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.795, None),  # 1: stop
    (1.4107, 1.0513, (1.544, 55.86)),
    (-71.7884, 0.2596, None),
    (-4.0749, 0.2307, (1.661, 20.37)),
    (4.2563, 0.2369, None),  # 5
    (5.7204, 0.2486, (1.661, 20.37)),
    (6.511, 1.0976, None),
    (-3.5019, 0.361, (1.544, 55.86)),
    (-39.3996, 0.1121, None),
    (-27.6266, 0.7087, (1.661, 20.37)),  # 10
    (-7.8418, 0.1, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.6589, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.281886e-03, -5.413496e-03, 1.159551e-02, -1.02165e-02, 3.065112e-03, 0.0, 0.0),
    3: (0.0, 8.966316e-02, -3.754461e-02, -1.783811e-02, 3.702686e-02, -1.337761e-02, 0.0, 0.0),
    4: (0.0, 3.110655e-01, -4.339445e-01, 4.099225e-01, -2.345778e-01, 2.750695e-01, -3.059832e-01, 1.201907e-01),
    5: (0.0, 2.23194e-01, -9.052611e-01, 4.865994e+00, -1.915243e+01, 4.445959e+01, -5.293218e+01, 2.560692e+01),
    6: (0.0, -1.634227e-01, -4.140807e-01, 3.028126e+00, -1.151734e+01, 2.479519e+01, -2.749298e+01, 1.237773e+01),
    7: (0.0, -4.991616e-02, 3.506411e-04, 4.740283e-01, -1.395365e+00, 2.640006e+00, -2.461e+00, 9.565873e-01),
    8: (0.0, 1.617039e-02, -1.193104e-01, 1.467208e-01, -7.789456e-02, 2.200851e-02, -3.176141e-03, 1.817583e-04),
    9: (0.0, 1.246625e-01, -2.017638e-01, 1.218299e-01, -3.891867e-02, 7.063161e-03, -8.916633e-04, 7.676139e-05),
    10: (0.0, 5.786059e-02, -4.064162e-02, -2.027872e-02, 2.920124e-02, -1.17419e-02, 2.094047e-03, -1.419642e-04),
    11: (0.0, -4.315439e-02, 2.024934e-02, -6.464286e-03, -1.961362e-03, 1.919056e-03, -4.487379e-04, 3.529453e-05),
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
