"""US8704937B2/example-4: miniature camera lens, 4 elements, 2.957 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 2.957 / 2.8
HALF_FIELD = 38.885

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.07, None),  # 1: stop
    (3.358, 0.653, (1.5447, 56.15)),
    (-1.989, 0.389, None),
    (-1.253, 0.291, (1.63469, 23.87)),
    (-4.026, 0.248, None),  # 5
    (-52.273, 0.75, (1.5447, 56.15)),
    (-1.038, 0.252, None),
    (2.627, 0.416, (1.5447, 56.15)),
    (0.788, 1.11, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.6077, -1.1952e-01, -9.3187e-02, -1.2283e-01, -2.5081e-01, 0.0, 0.0),
    3: (2.8526, -1.1855e-01, -8.6994e-02, 2.8101e-01, -3.2919e-01, 0.0, 0.0),
    4: (-8.4242, -5.5746e-01, 8.9087e-01, -2.1025e-01, -4.7462e-01, 2.9481e-01, 0.0),
    5: (-16.683, -1.4123e-01, 2.4849e-01, -8.2334e-03, -1.2869e-01, 4.3011e-02, 0.0),
    6: (-90.0, -1.2128e-01, 1.7167e-01, -2.9794e-01, 2.7435e-01, -9.6374e-02, 0.0),
    7: (-3.2207, -1.4159e-01, 2.3199e-01, -3.1249e-01, 2.0824e-01, -4.7847e-02, 0.0),
    8: (-60.102, -1.6058e-01, 1.946e-03, 4.5282e-02, -2.8771e-02, 9.5274e-03, -1.6555e-03),
    9: (-4.1253, -1.5754e-01, 7.9929e-02, -3.1247e-02, 7.8572e-03, -1.1691e-03, 7.6183e-05),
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
