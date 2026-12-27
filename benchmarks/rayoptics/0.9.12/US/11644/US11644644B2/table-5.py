"""US11644644B2/table-5: miniature camera lens, 3 elements, 1.788 mm, f/2.45. RayOptics 0.9.12.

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
EPD = 1.788 / 2.45
HALF_FIELD = 44.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.368, None),  # 1: stop
    (2.708, 0.317, (1.5444, 55.82)),
    (-6.617, 0.624, None),
    (-1.35, 0.524, (1.5444, 55.82)),
    (-0.567, 0.053, None),  # 5
    (0.772, 0.243, (1.64, 23.54)),
    (0.446, 0.619, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.238, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (9.4709, -7.6398e-01, 1.92e+01, -3.3552e+02, 3.285e+03, -1.9301e+04, 6.9522e+04, -1.5039e+05, 1.793e+05, -9.0506e+04),
    3: (104.54, -1.0618e+00, 3.1596e+01, -6.1622e+02, 8.0532e+03, -7.0927e+04, 4.1119e+05, -1.4903e+06, 3.0381e+06, -2.645e+06),
    4: (-2.5891, -2.2837e-01, 2.65e+00, -6.2196e+01, 5.5868e+02, -2.935e+03, 9.4206e+03, -1.7658e+04, 1.7635e+04, -7.2288e+03),
    5: (-2.3986, 8.3305e-02, -1.0635e+01, 1.0518e+02, -6.5744e+02, 2.6216e+03, -6.591e+03, 1.0018e+04, -8.3289e+03, 2.8955e+03),
    6: (-1.7966, -1.0893e+00, 1.3726e+00, -1.0815e+00, 7.5051e-01, -7.6432e-01, 7.7307e-01, -4.7805e-01, 1.534e-01, -1.9805e-02),
    7: (-2.8566, -6.6552e-01, 1.0697e+00, -1.3531e+00, 1.3425e+00, -1.0086e+00, 5.3208e-01, -1.811e-01, 3.5447e-02, -3.0329e-03),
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
