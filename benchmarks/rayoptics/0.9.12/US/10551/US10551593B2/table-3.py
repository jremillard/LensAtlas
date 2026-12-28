"""US10551593B2/table-3: wide-angle lens, 7 elements, 1.94 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.94 / 2
HALF_FIELD = 75.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-7.197, 1.0, (1.525, 56.282)),  # 1
    (3.378, 1.754, None),
    (-6.312, 0.55, (1.525, 56.282)),
    (16.978, 0.413, None),
    (4.69, 1.334, (1.636, 23.972)),  # 5
    (35.398, 0.236, None),
    (-14.353, 1.614, (1.847, 23.778)),
    (-3.719, 0.3425, None),
    (0.0, 0.3425, None),  # 9: stop
    (-11.729, 0.6, (1.923, 18.897)),  # 10
    (3.3, 2.357, (1.697, 55.532)),
    (-3.617, 0.1, None),
    (6.402, 1.593, (1.525, 56.282)),
    (-44.653, 0.16, None),
    (0.0, 0.4, (1.517, 64.167)),  # 15
    (0.0, 2.6, None),
    (0.0, 0.4, (1.517, 64.167)),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 5.4698e-03, -1.7776e-04, 4.3759e-06, -6.0374e-08, 4.1562e-10),
    2: (0.0, -2.1379e-02, 2.7285e-03, -1.2935e-04, 5.4697e-07, 1.357e-10),
    3: (2.37061789, 2.2603e-02, -3.5598e-03, 3.0887e-04, -8.3077e-06, 9.9753e-09),
    4: (21.10491474, 1.0533e-01, -2.0386e-02, -1.6181e-04, 3.1738e-04, -4.1357e-08),
    5: (3.152173374, 4.3596e-02, -1.9481e-02, 3.3988e-03, -4.8219e-04, 4.9754e-07),
    6: (98.98992138, 1.7986e-02, -4.3751e-03, 1.623e-03, -5.2264e-04, 2.7538e-07),
    13: (-0.101293929, 1.4683e-03, -1.0365e-03, 1.4882e-04, -6.2329e-06, -4.5682e-09),
    14: (-98.98823176, 6.0123e-03, -1.9094e-03, 1.9656e-04, -6.4506e-06, 7.6247e-10),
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


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl / 1.517}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
