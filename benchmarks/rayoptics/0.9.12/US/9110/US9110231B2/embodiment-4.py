"""US9110231B2/embodiment-4: camera lens, 9 elements, 1 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1 / 2.08
HALF_FIELD = 43.7166

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.2916, 0.0601, (1.8042, 46.5)),  # 1
    (0.6034, 0.4072, None),
    (-19.3282, 0.0515, (1.525, 70.3)),
    (1.6386, 0.2471, None),
    (1.6411, 0.1279, (2.001, 29.1)),  # 5
    (-5.4728, 0.1705, None),
    (-1.6813, 0.0515, (1.72825, 28.3)),
    (0.8573, 0.254, (1.8042, 46.5)),
    (-1.2649, 0.0799, None),
    (0.0, 0.3129, None),  # 10: stop
    (-1.1666, 0.0472, (1.88661, 35)),
    (-5.6524, 0.076, None),
    (-1.5454, 0.0976, (1.8042, 46.5)),
    (-0.827, 0.0043, None),
    (-4.9486, 0.2577, (1.59349, 67)),  # 15
    (-0.6796, 0.0649, None),
    (-2.1982, 0.0515, (1.75211, 25)),
    (12.1236, 1.286368, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 3.02183e-03, 1.64274e-01, -9.88142e-01, 3.35704e+00, -4.45227e+00),
    11: (0.0, -1.07672e+00, 7.93832e-01, -4.29162e+01, 2.7461e+02, -9.74823e+02),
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
