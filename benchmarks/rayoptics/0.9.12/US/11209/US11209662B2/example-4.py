"""US11209662B2/example-4: camera lens, 8 elements, 23.723 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 23.723 / 2.06
HALF_FIELD = 31.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.25005, 0.9, (1.51742, 52.43)),  # 1
    (25.0893, 7.16, None),
    (14.4433, 2.83, (1.72916, 54.68)),
    (52.81273, 0.8, None),
    (0.0, 6.19, None),  # 5: stop
    (-12.97731, 1.51, (1.92286, 18.9)),
    (249.98955, 0.12, None),
    (339.9595, 3.46, (2.001, 29.13)),
    (-14.7355, 0.2, None),
    (19.94176, 3.55, (1.80139, 45.45)),  # 10
    (43.21446, 2.86, None),
    (-8.88254, 2.33, (1.7725, 49.46)),
    (-6.93663, 1.99, None),
    (-10.80159, 1.1, (1.8061, 40.73)),
    (-398.60564, 0.5, None),  # 15
    (88.19997, 2.05, (2.0033, 28.27)),
    (0.0, 2.3, None),
    (0.0, 1.3, (1.5168, 64.2)),
    (0.0, 2.273337, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    10: (-1.0, 1.2361536e-04, -1.7952705e-04, 1.2156857e-04, -4.5631133e-05, 6.9488431e-06, 1.0286466e-06, -6.2296967e-07, 6.473795e-08, 1.2179748e-08, -3.0532056e-09, 2.4412558e-11, 4.7053928e-11, -3.2771863e-12, -2.7597934e-13, 3.7610267e-14, -1.5761267e-16, -1.3311089e-16, 4.8479742e-18),
    11: (-1.0, 6.7715842e-04, -4.1425341e-04, 1.2653966e-04, 6.1054567e-06, -1.0862466e-05, 1.3853889e-06, 3.2594406e-07, -9.5926166e-08, -2.7143511e-10, 2.565551e-09, -1.9885188e-10, -3.0190412e-11, 4.4126934e-12, 1.0001027e-13, -3.9589315e-14, 8.9243256e-16, 1.2997048e-16, -5.9047709e-18),
    12: (-1.0, 7.3375926e-04, 4.0577516e-05, 2.1507325e-05, 9.2743038e-05, -1.6663577e-05, -3.3484268e-06, 1.030014e-06, 1.9066379e-08, -2.7359678e-08, 1.2662273e-09, 3.7431375e-10, -3.1183411e-11, -2.7344506e-12, 3.1687969e-13, 8.9334538e-15, -1.4594673e-15, -8.5882191e-18, 2.5198886e-18),
    13: (-1.0, -3.4225886e-04, 1.6788827e-03, -2.2451202e-04, 3.9677625e-05, 8.8117044e-06, -5.1320845e-06, 1.9937443e-07, 1.8340978e-07, -1.9861605e-08, -3.1019306e-09, 5.2819868e-10, 2.1406287e-11, -6.6702412e-12, 2.7162213e-14, 4.2461358e-14, -1.2186808e-15, -1.0554479e-16, 4.5661429e-18),
    14: (-0.1, -4.5371352e-05, 2.3464362e-03, 2.859333e-04, -1.5325818e-04, -2.2409897e-05, 7.5838102e-06, 8.4926897e-07, -2.567046e-07, -1.8649679e-08, 5.6963902e-09, 2.4690638e-10, -8.1081292e-11, -1.9950289e-12, 7.2304074e-13, 8.6925197e-15, -3.6487667e-15, -1.6806793e-17, 8.0797604e-18),
    15: (-0.1, -9.9084334e-04, 1.8050948e-03, 5.7894773e-05, -1.491805e-04, 6.3781714e-06, 5.4202711e-06, -4.9708598e-07, -1.0474742e-07, 1.4408163e-08, 1.0394955e-09, -2.205314e-10, -3.2950819e-12, 1.9001009e-12, -2.9929285e-14, -8.6762054e-15, 2.9780036e-16, 1.6470191e-17, -7.6848746e-19),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
# From surface 17, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
