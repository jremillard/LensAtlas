"""US8934176B2/example-6: camera lens, 11 elements, 10.3 mm, f/3.64. RayOptics 0.9.12.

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
EPD = 10.3 / 3.64
HALF_FIELD = 39.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.59, 1.8, (1.77377, 47.17)),  # 1
    (8.3834, 5.81, None),
    (-330.2204, 0.8, (1.755, 52.32)),
    (20.4287, 0.9, None),
    (34.6426, 1.58, (1.69895, 30.13)),  # 5
    (56.8065, 0.2, None),
    (17.3398, 2.42, (1.80518, 25.42)),
    (40.5926, 23.8288, None),
    (38.9358, 0.8, (1.84666, 23.78)),
    (20.3696, 2.02, (1.64, 60.08)),  # 10
    (-52.1553, 3.0141, None),
    (0.0, 0.4, None),
    (0.0, 0.4, None),  # 13: stop
    (8.7558, 2.14, (1.603, 65.44)),
    (11.3294, 2.22, None),  # 15
    (25.7295, 1.53, (1.77377, 47.17)),
    (836.1941, 0.55, None),
    (0.0, 1.15, None),
    (-63.5509, 1.9, (1.497, 81.54)),
    (-10.3135, 0.8, (1.83481, 42.71)),  # 20
    (12.9668, 0.5, None),
    (13.3652, 2.59, (1.6691, 55.42)),
    (-20.7258, 18.438971, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3105, 2.9268e-06, 5.0186e-08, 2.072e-09, -2.1936e-11),
    17: (10.0, 1.1167e-05, 1.2804e-06, -9.7386e-08, 2.7299e-09),
    23: (2.1942, 1.5565e-04, 1.5752e-06, 1.961e-08, 9.0671e-11),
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
