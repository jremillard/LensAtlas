"""US9739985B2/example-1: wide-angle lens, 14 elements, 5.37 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.37 / 2.65
HALF_FIELD = 66.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-7.667, 5.0, (1.491, 57.58)),  # 1: stop
    (-14.679, 7.01, None),
    (44.56, 2.0, (1.84666, 23.78)),
    (16.283, 6.61, None),
    (48.801, 1.6, (1.7725, 49.6)),  # 5
    (13.394, 0.39, (1.52516, 53.74)),
    (16.289, 7.14, None),
    (-73.236, 6.08, (1.62004, 36.26)),
    (-15.126, 4.47, (1.62299, 58.16)),
    (13.599, 8.59, (1.69895, 30.13)),  # 10
    (-47.255, 0.3, None),
    (25.535, 9.09, (1.6398, 34.46)),
    (-5136.625, 3.02, None),
    (-25.698, 0.8, (1.80518, 25.42)),
    (57.659, 0.2, None),  # 15
    (15.345, 3.71, (1.58313, 59.38)),
    (-22.489, 0.43, None),
    (82.685, 4.72, (1.48749, 70.23)),
    (-6.705, 0.9, (1.788, 47.37)),
    (-10.489, 0.2, None),  # 20
    (-36.349, 1.01, (1.90366, 31.32)),
    (14.756, 5.33, (1.48749, 70.23)),
    (-14.257, 17.11, None),
    (0.0, 1.05, (1.51633, 64.14)),
    (0.0, -0.009302, None),  # 25
]

ASPHERES = {  # surface: K, A3, A4, ... A17
    1: (-9.5719853, 1.592033e-04, 6.4277187e-05, -2.6245798e-06, -7.1646538e-08, 5.1438943e-09, 9.9715036e-11, -1.1116671e-11, 1.6215062e-13, 3.4757273e-15, -7.7401079e-17, -7.935592e-19, 9.5118328e-21, 4.6228745e-22, -5.6928839e-24, 0.0),
    2: (-27.745798, 3.1483054e-03, -1.8375107e-04, 1.7446259e-06, 8.124304e-07, -3.8682623e-08, -1.491686e-09, 1.1301006e-10, 3.7654535e-13, -1.0885401e-13, -7.524583e-17, 6.9978942e-17, 9.569968e-20, -3.719298e-20, 3.8630982e-22, 0.0),
    7: (0.0, -2.9417969e-14, -3.2281069e-04, 2.9977372e-04, -1.3091277e-04, 5.2176877e-05, -1.861464e-05, 5.1016092e-06, -1.0105382e-06, 1.4477177e-07, -1.5192709e-08, 1.171367e-09, -6.4910335e-11, 2.423128e-12, -5.2884401e-14, 4.7615141e-16),
    16: (0.0, 0.0, 9.404633e-05, 0.0, 3.8512134e-06, 0.0, -3.2621542e-08, 0.0, 1.476149e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    17: (0.0, 0.0, 2.7856592e-04, 0.0, 2.1936506e-06, 0.0, 3.769443e-08, 0.0, 6.9126049e-10, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
