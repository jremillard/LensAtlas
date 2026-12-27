"""US9958656B2/example-7: wide-angle lens, 16 elements, 6.12 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 6.12 / 2.88
HALF_FIELD = 61.105

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (39.821, 1.75, (1.816, 46.62)),  # 1
    (23.0, 11.06, None),
    (24.731, 2.0, (1.497, 81.54)),
    (8.505, 8.88, None),
    (65.085, 1.4, (1.497, 81.54)),  # 5
    (22.582, 7.72, None),
    (-43.136, 1.15, (1.91082, 35.25)),
    (66.088, 2.39, None),
    (57.694, 3.04, (2.00069, 25.46)),
    (-107.399, 21.86, None),  # 10
    (25.107, 0.5, (1.92286, 18.9)),
    (11.99, 3.53, (1.78472, 25.68)),
    (-194.983, 4.8, None),
    (0.0, 0.75, None),  # 14: stop
    (29.226, 1.85, (1.43875, 94.93)),  # 15
    (-43.198, 1.5, None),
    (229.273, 4.1, (1.497, 81.54)),
    (-14.418, 0.38, None),
    (-13.567, 0.5, (1.816, 46.62)),
    (29.367, 4.25, None),  # 20
    (35.89, 1.16, (1.883, 40.76)),
    (33.343, 0.1, None),
    (13.255, 0.65, (1.74, 28.3)),
    (9.293, 3.49, (1.43875, 94.93)),
    (342.739, 1.26, None),  # 25
    (21.049, 3.27, (1.7552, 27.51)),
    (-20.772, 0.23, None),
    (-27.32, 0.5, (1.85026, 32.27)),
    (10.5, 4.0, (1.55332, 71.68)),
    (-29.453, 14.39, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 8.40972e-06, -1.96312e-07, 6.33572e-10, -6.59131e-13, 0.0),
    4: (-0.781, 2.71176e-06, 1.07377e-07, -1.03654e-08, 4.69259e-11, -6.74201e-14),
    6: (-19.553, 2.45719e-04, -2.71891e-06, 4.36132e-08, -3.26819e-10, 1.23213e-12),
    30: (7.364, 1.38265e-04, 8.12349e-08, 1.19526e-08, -6.263e-11, 0.0),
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
