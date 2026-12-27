"""US11644645B2/embodiment-1: wide-angle lens, 4 elements, 1.401 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.401 / 2.2
HALF_FIELD = 57.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.793, None),  # 1: stop
    (-7.178, 0.304, (1.5346, 55.69)),
    (2.432, 0.498, None),
    (3.243, 0.898, (1.5346, 55.69)),
    (3.803, 0.069, None),  # 5
    (0.902, 0.899, (1.5346, 55.69)),
    (-0.776, 0.03, None),
    (2.035, 0.336, (1.67, 19.39)),
    (0.6, 0.318, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 10
    (0.0, 0.459, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-74.673, 8.1623e-01, -1.1771e+00, -1.9339e-01, 1.1783e+01, -4.3232e+01, 8.2895e+01, -9.1095e+01, 5.4167e+01, -1.3507e+01),
    3: (11.378, 1.3775e+00, -3.9706e+00, 2.2027e+01, 1.3342e+01, -1.3039e+03, 1.001e+04, -3.5793e+04, 6.3759e+04, -4.5518e+04),
    4: (45.576, -1.2847e-01, -6.084e+00, 1.2704e+02, -1.5653e+03, 7.2957e+03, 3.0554e+04, -5.2962e+05, 2.3352e+06, -3.5568e+06),
    5: (-99.89, -1.7148e+00, 4.3628e+00, -7.6608e+00, -3.919e+01, 3.2232e+02, -1.0645e+03, 1.9237e+03, -1.8591e+03, 7.5282e+02),
    6: (-6.4493, -5.2258e-01, 2.9377e+00, -1.6561e+01, 5.8898e+01, -1.3491e+02, 1.6253e+02, -3.6228e+01, -1.2614e+02, 9.6534e+01),
    7: (-1.4764, 1.5239e+00, -6.8957e+00, 2.3827e+01, -6.5769e+01, 1.3008e+02, -1.755e+02, 1.5237e+02, -7.6496e+01, 1.6843e+01),
    8: (-2.4078, -3.6905e-01, -1.9276e+00, 4.9025e+00, -8.981e+00, 1.484e+01, -1.7728e+01, 1.3358e+01, -5.6437e+00, 1.0173e+00),
    9: (-4.6973, -2.8394e-01, -4.2564e-01, 1.672e+00, -2.589e+00, 2.4468e+00, -1.4869e+00, 5.6459e-01, -1.2165e-01, 1.1333e-02),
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
