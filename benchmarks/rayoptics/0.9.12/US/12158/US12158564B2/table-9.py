"""US12158564B2/table-9: wide-angle lens, 5 elements, 2.242 mm, f/2.29. RayOptics 0.9.12.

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
EPD = 2.242 / 2.29
HALF_FIELD = 52.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.036, None),  # 1: stop
    (2.544, 0.551, (1.5444, 55.95)),
    (-4.095, 0.151, None),
    (112.825, 0.34, (1.5444, 55.95)),
    (-5527.62, 0.17, None),  # 5
    (-1.618, 0.206, (1.67, 19.24)),
    (-6.716, 0.064, None),
    (-15.501, 0.663, (1.5444, 55.95)),
    (-1.04, 0.03, None),
    (0.921, 0.471, (1.5346, 56.12)),  # 10
    (0.572, 0.672, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.168, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-52.536, 2.9121e-01, -2.2552e+00, 1.7222e+01, -1.4231e+02, 8.0808e+02, -2.8159e+03, 5.3267e+03, -4.1665e+03, -8.5126e+01),
    3: (30.42, -4.7004e-01, 6.3877e-01, -4.3905e+00, 1.3274e+01, 2.5553e+00, -1.4847e+02, 4.7142e+02, -6.6436e+02, 3.742e+02),
    4: (-217200.0, -6.8306e-01, 1.7723e+00, -1.6682e+01, 1.0352e+02, -4.5132e+02, 1.3033e+03, -2.3455e+03, 2.3526e+03, -1.0067e+03),
    5: (-111200.0, -7.7319e-01, 2.2235e+00, -7.7792e+00, 2.1649e+01, -4.0976e+01, 4.0211e+01, -1.113e+01, -1.0128e+01, 5.9939e+00),
    6: (0.97029, -1.7667e+00, 6.0117e+00, -1.2196e+01, 2.7992e+01, -6.6944e+01, 1.1709e+02, -1.2609e+02, 7.4281e+01, -1.8304e+01),
    7: (-354.69, -1.347e+00, 5.0141e+00, -1.7053e+01, 4.7013e+01, -9.1405e+01, 1.1938e+02, -9.7951e+01, 4.5064e+01, -8.8146e+00),
    8: (23.629, 5.7419e-01, -1.4764e+00, 1.8884e+00, -9.2764e-01, -1.3493e+00, 2.9642e+00, -2.4634e+00, 1.0101e+00, -1.7014e-01),
    9: (-1.9331, 1.7638e-01, 5.6022e-01, -1.9206e+00, 2.7109e+00, -2.3144e+00, 1.2466e+00, -3.9767e-01, 6.5372e-02, -3.963e-03),
    10: (-5.1141, 3.8687e-02, -4.1039e-01, 4.6437e-01, -3.4576e-01, 1.7332e-01, -5.3546e-02, 9.5642e-03, -8.9197e-04, 3.2751e-05),
    11: (-2.7314, -1.1883e-01, 2.2257e-02, 1.4323e-02, -1.2183e-02, 4.2843e-03, -8.5385e-04, 9.8624e-05, -6.0507e-06, 1.484e-07),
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
