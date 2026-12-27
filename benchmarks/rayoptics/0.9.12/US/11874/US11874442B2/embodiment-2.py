"""US11874442B2/embodiment-2: wide-angle lens, 5 elements, 1.965 mm, f/2.22. RayOptics 0.9.12.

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
EPD = 1.965 / 2.22
HALF_FIELD = 61.11

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.082, None),  # 1: stop
    (-3.342, 0.333, (1.5444, 55.82)),
    (9.983, 0.696, None),
    (1.931, 0.7, (1.5444, 55.82)),
    (-2.234, 0.06, None),  # 5
    (4.827, 0.225, (1.67, 19.39)),
    (2.409, 0.28, None),
    (-2.388, 0.787, (1.5346, 55.69)),
    (-0.788, 0.048, None),
    (1.429, 0.475, (1.661, 20.53)),  # 10
    (0.661, 0.65, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.382, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (3.6983, 6.2649e-01, -1.0143e+00, 1.7114e+00, -2.2524e+00, 2.1279e+00, -1.3611e+00, 5.5251e-01, -1.2824e-01, 1.2979e-02),
    3: (29.921, 8.8871e-01, -2.1339e+00, 1.0661e+01, -4.2501e+01, 1.1662e+02, -2.0768e+02, 2.3179e+02, -1.4713e+02, 3.9995e+01),
    4: (-15.301, 1.487e-01, 4.2054e+00, -7.695e+01, 7.5531e+02, -4.5838e+03, 1.7539e+04, -4.1242e+04, 5.4316e+04, -3.0554e+04),
    5: (4.2469, -3.1309e-01, 1.2636e+00, -9.0806e+00, 5.0036e+01, -1.819e+02, 4.2082e+02, -6.1532e+02, 5.142e+02, -1.8373e+02),
    6: (-90.056, -3.1182e-01, -1.8302e+00, 1.4941e+01, -6.5343e+01, 1.7403e+02, -2.842e+02, 2.6214e+02, -1.207e+02, 2.2042e+01),
    7: (-0.2193, -7.7675e-02, -1.4616e+00, 9.1521e+00, -3.2197e+01, 7.1775e+01, -1.0166e+02, 8.8168e+01, -4.2554e+01, 8.7383e+00),
    8: (-37.925, 2.237e-01, -7.9184e-01, 2.3442e+00, -4.5067e+00, 5.514e+00, -4.2851e+00, 2.0546e+00, -5.562e-01, 6.4849e-02),
    9: (-2.1399, 1.6291e-01, -5.2666e-01, 8.7923e-01, -7.5896e-01, 3.878e-01, -1.5505e-01, 7.3011e-02, -2.7113e-02, 4.1852e-03),
    10: (-2.7999, -2.7268e-01, -4.6819e-02, 4.0332e-01, -5.4714e-01, 4.094e-01, -1.9602e-01, 5.9482e-02, -1.0185e-02, 7.3515e-04),
    11: (-3.7531, -2.2973e-01, 2.0753e-01, -1.362e-01, 6.0201e-02, -1.789e-02, 3.4388e-03, -3.9642e-04, 2.312e-05, -4.0098e-07),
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
