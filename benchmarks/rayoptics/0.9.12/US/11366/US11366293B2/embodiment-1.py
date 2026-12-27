"""US11366293B2/embodiment-1: wide-angle lens, 4 elements, 1.049 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.049 / 2.2
HALF_FIELD = 51.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.429, None),  # 1: stop
    (2.942, 0.223, (1.6153, 25.94)),
    (0.898, 0.219, None),
    (6.204, 0.904, (1.5444, 55.82)),
    (1.227, 0.072, None),  # 5
    (0.463, 0.952, (1.5444, 55.82)),
    (-0.606, 0.172, None),
    (-0.308, 0.298, (1.67, 19.39)),
    (-0.489, 0.191, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 10
    (0.0, 0.379, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (13.463, 1.6614e+00, -6.197e+00, 3.8458e+01, -1.8366e+02, 5.946e+02, -9.9973e+02, 6.0367e+02, -4.6717e+01, 6.5264e+02),
    3: (4.463, 2.4259e+00, -2.4024e+01, 1.025e+03, -2.4528e+04, 3.1392e+05, -2.0956e+06, 6.0667e+06, 1.4377e+06, -3.2156e+07),
    4: (-167.14, 2.1874e-01, 5.7987e+00, -1.0237e+02, 1.2639e+03, -9.3186e+03, 2.3028e+04, -3.0467e+03, 1.1048e+06, 1.934e+07),
    5: (-95.748, -3.1332e+00, 1.1688e+01, -4.1794e+01, 9.9136e+01, -1.3206e+02, 7.0335e+01, 6.3024e+00, 4.0469e+00, 8.4498e+00),
    6: (-6.2768, 5.8158e-02, -8.1868e-01, 3.3175e+00, -1.0898e+01, 2.0808e+01, -1.949e+01, 6.4154e+00, 1.2094e-02, 3.8235e-01),
    7: (-1.1497, 1.4686e+00, -4.2281e+00, 1.1008e+01, -2.7988e+01, 4.6604e+01, -4.0885e+01, 1.4449e+01, -1.3932e-02, -5.2195e-02),
    8: (-2.0876, -1.1647e+00, 1.0324e+01, -3.5015e+01, 6.5347e+01, -7.2213e+01, 4.3972e+01, -1.1184e+01, 3.6173e-02, 5.998e-02),
    9: (-3.6064, -1.2976e+00, 6.8932e+00, -1.2875e+01, 1.2599e+01, -6.8734e+00, 1.9542e+00, -2.1381e-01, 1.5127e-03, -1.2645e-03),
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
