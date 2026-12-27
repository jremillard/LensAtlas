"""US12379577B2/example-1: wide-angle lens, 7 elements, 4.92 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.92 / 1.8
HALF_FIELD = 47.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.9696, 0.5761, (1.535, 55.69)),  # 1
    (8.3824, 0.0649, None),
    (0.0, 0.5342, None),  # 3: stop
    (-37.463, 0.603, (1.535, 55.69)),
    (-3.5862, 0.0666, None),  # 5
    (-19.1467, 0.29, (1.671, 19.24)),
    (10.2844, 0.2876, None),
    (-22.144, 0.5561, (1.639, 23.52)),
    (34.1731, 0.2783, None),
    (-3.7063, 0.6337, (1.614, 25.59)),  # 10
    (-2.695, 0.065, None),
    (1.8901, 0.5863, (1.535, 55.69)),
    (3.0274, 0.6665, None),
    (5.9039, 0.501, (1.661, 20.37)),
    (2.0265, 0.3731, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.7392, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-2.431892, 6.418554e-03, -2.348367e-03, -4.453116e-03, 9.089699e-03, -1.16639e-02, 7.827073e-03, -3.004209e-03, 6.174587e-04, -5.252064e-05),
    2: (0.0, -8.38121e-03, -1.851117e-02, 4.419062e-02, -8.296773e-02, 9.126999e-02, -6.235786e-02, 2.577297e-02, -5.844065e-03, 5.528373e-04),
    4: (0.0, -9.186036e-04, -1.327319e-01, 4.056604e-01, -7.687132e-01, 9.019172e-01, -6.663e-01, 3.014754e-01, -7.622953e-02, 8.233619e-03),
    5: (0.7030967, 5.789547e-02, -1.623163e-01, 1.267072e-01, -1.310602e-02, -6.912905e-02, 6.837358e-02, -3.120547e-02, 7.215238e-03, -6.84559e-04),
    6: (0.0, 9.713788e-02, -2.19995e-01, 1.320647e-01, 6.667981e-02, -2.154014e-01, 1.972148e-01, -9.296984e-02, 2.267052e-02, -2.263376e-03),
    7: (0.0, 7.887578e-02, -1.902509e-01, 2.45356e-01, -2.184234e-01, 1.291832e-01, -4.943658e-02, 1.174304e-02, -1.574917e-03, 9.1058e-05),
    8: (0.0, 1.372524e-02, -1.578319e-01, 1.834876e-01, -8.986731e-02, 1.172659e-02, 8.113297e-03, -4.224029e-03, 8.025495e-04, -5.713798e-05),
    9: (0.0, 9.583581e-02, -1.980589e-01, 1.609688e-01, -9.649281e-02, 4.385749e-02, -1.411938e-02, 2.955302e-03, -3.533399e-04, 1.806804e-05),
    10: (-13.04594, 1.949442e-01, -1.201404e-01, 4.35829e-02, -7.926872e-03, -2.902707e-04, 4.389329e-04, -8.527369e-05, 7.113102e-06, -2.201023e-07),
    11: (-3.810076, 5.030324e-03, 2.779904e-02, -1.64352e-03, -5.321411e-03, 2.206409e-03, -4.180369e-04, 4.320251e-05, -2.359329e-06, 5.340951e-08),
    12: (-8.840349, 7.259213e-02, -5.150102e-02, 1.374229e-02, -1.903133e-03, 1.904854e-05, 3.606352e-05, -5.250148e-06, 3.096506e-07, -6.840953e-09),
    13: (-1.616896, 7.052777e-02, -6.266415e-02, 2.215991e-02, -4.906894e-03, 7.135877e-04, -6.756968e-05, 3.979151e-06, -1.311089e-07, 1.831721e-09),
    14: (0.7009283, -4.328516e-02, -7.336503e-03, 6.90733e-03, -1.796265e-03, 2.515387e-04, -2.102395e-05, 1.049477e-06, -2.890755e-08, 3.382408e-10),
    15: (-3.127274, -6.210609e-02, 1.543159e-02, -2.638633e-03, 3.50689e-04, -3.575497e-05, 2.555943e-06, -1.162103e-07, 2.971239e-09, -3.231999e-11),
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
