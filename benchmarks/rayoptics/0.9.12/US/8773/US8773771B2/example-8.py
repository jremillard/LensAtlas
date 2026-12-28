"""US8773771B2/example-8: miniature camera lens, 4 elements, 3 mm, f/2.7. RayOptics 0.9.12.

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
EPD = 3 / 2.7
HALF_FIELD = 37.48

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.02, None),  # 1: stop
    (2.229, 0.64, (1.53368, 55.9)),
    (-1.48, 0.05, None),
    (-3.79, 0.44, (1.61421, 25.6)),
    (2.165, 0.44, None),  # 5
    (-3.256, 0.81, (1.53368, 55.9)),
    (-0.614, 0.11, None),
    (-8.994, 0.4, (1.53368, 55.9)),
    (0.772, 0.68, None),
    (0.0, 0.3, (1.51633, 64.14)),  # 10
    (0.0, 0.28, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.752, -9.23846e-02, -6.51163e-02, -2.62825e-01, 7.21874e-02, -8.47073e-03, 0.0, 0.0),
    3: (-11.875, -3.55736e-01, 3.54209e-01, -2.32499e-01, -2.17661e-02, 1.34921e-01, 0.0, 0.0),
    4: (-105.486, -2.26646e-01, 2.21163e-01, 3.13503e-01, -7.90071e-02, -1.60029e-01, 0.0, 0.0),
    5: (-15.234, 4.91755e-02, -7.37328e-02, 4.87899e-02, 4.03077e-02, -2.45237e-02, 0.0, 0.0),
    6: (1.209, -1.47938e-01, 3.52452e-01, -2.82518e-01, 6.19811e-02, -8.37973e-03, -1.01549e-02, -2.01662e-02),
    7: (-3.241, -2.88986e-01, 3.34359e-01, -1.0787e-01, 1.32379e-02, 9.38235e-04, 3.51121e-04, 4.1595e-04),
    9: (-6.93, -8.4653e-02, 2.09949e-02, -4.85174e-03, 4.52464e-04, -1.57481e-06, -1.59823e-06, -1.86998e-06),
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
