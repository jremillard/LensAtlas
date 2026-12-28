"""US12554178B2/example-1: telephoto lens, 18 elements, 179.88 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 179.88 / 3.6
HALF_FIELD = 6.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (174.719, 4.93, (1.48749, 70.2)),  # 1
    (-267.02, 2.0, None),
    (80.513, 4.62, (1.49684, 81.7)),
    (285.557, 5.29, None),
    (50.471, 7.23, (1.49629, 82)),  # 5
    (-511.388, 1.93, (1.70967, 56.3)),
    (41.048, 45.15, None),
    (41.7, 4.87, (1.49619, 82)),
    (-6326.86, 0.2, None),
    (68.544, 1.42, (1.77124, 50.5)),  # 10
    (27.709, 5.2, (1.49599, 82.1)),
    (-888.343, 2.82, None),
    (0.0, 3.31, None),  # 13: stop
    (-119.115, 1.72, (1.81505, 46.8)),
    (44.102, 2.36, None),  # 15
    (-85.452, 1.75, (1.81509, 46.8)),
    (54.42, 3.23, (1.90264, 19.5)),
    (-416.345, 11.4, None),
    (112.731, 1.87, (1.9233, 18.9)),
    (54.385, 1.96, None),  # 20
    (61.745, 6.27, (1.58313, 59.4)),
    (-38.905, 1.91, None),
    (47.66, 8.2, (1.497, 81.5)),
    (-37.336, 1.72, None),
    (-139.574, 1.88, (1.58313, 59.4)),  # 25
    (29.777, 6.85, None),
    (-88.136, 4.55, (1.72165, 44.2)),
    (-28.483, 1.98, (1.49652, 82)),
    (81.833, 16.86, None),
    (-67.083, 1.99, (1.59885, 67.4)),  # 30
    (271.152, 0.18, None),
    (37.993, 5.43, (1.49939, 76.3)),
    (112.075, 27.03, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -3.48002e-06, -6.5624e-09, 4.08341e-11, -5.5583e-14),
    22: (0.0, 6.17521e-06, -4.89932e-09, 1.54432e-11, -9.57953e-15),
    23: (0.0, 2.09252e-06, -6.35516e-10, 1.32715e-12, 2.01394e-15),
    24: (0.0, 5.96878e-06, -2.65107e-09, 7.36761e-12, -3.82552e-15),
    25: (0.0, 1.9606e-05, -7.08573e-08, 1.51309e-10, -1.46756e-13),
    26: (0.0, 1.78945e-05, -5.37049e-08, 7.12464e-11, 7.47341e-15),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
