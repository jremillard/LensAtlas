"""US11269162B2/embodiment-3: miniature camera lens, 7 elements, 5.286 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 5.286 / 1.9
HALF_FIELD = 36.545

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.253, None),  # 1: stop
    (2.563, 0.667, (1.5439, 55.95)),
    (3.626, 0.206, None),
    (4.223, 0.631, (1.5439, 55.95)),
    (-7.448, 0.055, None),  # 5
    (50.62, 0.23, (1.6713, 19.24)),
    (7.125, 0.697, None),
    (-7.841, 0.275, (2.154, 17.15)),
    (93.329, 0.159, None),
    (2.45, 0.722, (1.6397, 23.53)),  # 10
    (14.072, 0.925, None),
    (66.901, 0.446, (1.6397, 23.53)),
    (3.659, 0.054, None),
    (4.415, 0.416, (2.154, 17.15)),
    (3.611, 0.167, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.624, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.7458e-02, -6.4242e-03, -2.714e-04, -6.1794e-04, -1.2797e-04, 1.1906e-04, -1.8275e-06),
    3: (0.0, -3.5283e-02, -9.4065e-03, 5.9995e-04, 6.1113e-04, 6.1118e-04, -2.4414e-04, 4.513e-06),
    4: (0.0, -1.8694e-02, -1.1907e-03, 2.3694e-03, 1.4932e-03, -3.0666e-04, -2.5398e-05, -4.0498e-05),
    5: (0.0, -1.1088e-02, -2.3023e-03, 1.1507e-03, 5.1953e-04, 6.0028e-05, 1.7337e-05, -3.5815e-05),
    6: (0.0, -9.3188e-04, -2.2058e-02, 2.4723e-03, -3.5185e-03, 8.0806e-03, -3.2835e-03, 4.278e-04),
    7: (0.0, 1.6474e-02, -4.4724e-02, 5.2646e-02, -6.388e-02, 4.7434e-02, -1.7118e-02, 2.5097e-03),
    8: (0.0, -6.3207e-02, 9.5043e-02, -1.003e-01, 7.6259e-02, -4.4042e-02, 1.4957e-02, -2.0497e-03),
    9: (0.0, -1.7905e-01, 2.0769e-01, -1.7759e-01, 1.0655e-01, -4.4551e-02, 1.1162e-02, -1.1868e-03),
    10: (0.0, -2.231e-01, 1.7255e-01, -1.3051e-01, 6.8145e-02, -2.3907e-02, 4.7156e-03, -3.9003e-04),
    11: (0.0, -1.9441e-02, -2.3217e-02, 2.114e-02, -1.0833e-02, 3.009e-03, -4.5649e-04, 3.0083e-05),
    12: (-73899.0, -8.4256e-02, -6.5256e-03, 1.3548e-02, -3.7176e-03, 1.0464e-04, 8.1394e-05, -7.8711e-06),
    13: (0.0, -1.7178e-02, -3.1502e-02, 1.7957e-02, -4.7794e-03, 6.7927e-04, -5.0276e-05, 1.5265e-06),
    14: (0.0, -2.7095e-02, -7.0006e-03, 6.1877e-03, -1.9316e-03, 2.9747e-04, -2.28e-05, 6.9434e-07),
    15: (0.0, -7.8492e-02, 2.5667e-02, -5.9536e-03, 8.0321e-04, -6.1593e-05, 2.4577e-06, -3.9429e-08),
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
