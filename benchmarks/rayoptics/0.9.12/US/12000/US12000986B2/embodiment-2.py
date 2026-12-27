"""US12000986B2/embodiment-2: miniature camera lens, 5 elements, 3.87 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 3.87 / 1.9
HALF_FIELD = 39.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.403, None),  # 1: stop
    (1.466, 0.594, (1.5444, 55.82)),
    (5.518, 0.106, None),
    (-231.218, 0.22, (1.67, 19.39)),
    (5.929, 0.36, None),  # 5
    (8.372, 0.23, (1.661, 20.53)),
    (9.915, 0.719, None),
    (-265.606, 0.647, (1.5444, 55.82)),
    (-1.321, 0.312, None),
    (-6.432, 0.339, (1.5346, 55.69)),  # 10
    (1.256, 0.4, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.483, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.1423, 4.1906e-02, 4.1406e-02, 7.5377e-02, -8.2947e-01, 2.6569e+00, -4.3348e+00, 3.9088e+00, -1.8437e+00, 3.5158e-01),
    3: (13.603, -3.3718e-02, -5.6512e-01, 4.5881e+00, -1.8776e+01, 4.5908e+01, -6.8951e+01, 6.2426e+01, -3.1319e+01, 6.6892e+00),
    4: (10.0, -7.8847e-02, -1.0838e-02, 1.8965e+00, -9.4265e+00, 2.6394e+01, -4.5204e+01, 4.6514e+01, -2.6344e+01, 6.3004e+00),
    5: (5.6703, -3.5442e-02, 1.1478e-01, 3.7166e-01, -5.5893e-01, -3.1781e+00, 1.3926e+01, -2.3445e+01, 1.8899e+01, -6.0088e+00),
    6: (28.304, -2.421e-01, 3.5152e-01, -3.0096e+00, 1.435e+01, -4.2107e+01, 7.6438e+01, -8.3948e+01, 5.1182e+01, -1.3279e+01),
    7: (-39.721, -1.9653e-01, 3.4991e-01, -1.9884e+00, 6.4886e+00, -1.3197e+01, 1.6885e+01, -1.32e+01, 5.7781e+00, -1.0814e+00),
    8: (44.0, 5.212e-02, -1.6557e-01, 3.3345e-01, -4.0311e-01, 3.0977e-01, -1.5294e-01, 4.5366e-02, -7.2218e-03, 4.7134e-04),
    9: (-1.2067, 1.8724e-01, -2.1575e-01, 1.6333e-01, 8.3276e-03, -7.632e-02, 4.3414e-02, -1.1212e-02, 1.4162e-03, -7.0558e-05),
    10: (4.1506, -2.3848e-01, 1.4352e-01, -1.2964e-02, -1.4938e-02, 6.6257e-03, -1.2526e-03, 1.1959e-04, -5.1994e-06, 6.156e-08),
    11: (-7.4367, -1.6176e-01, 1.1551e-01, -5.4921e-02, 1.7506e-02, -3.6979e-03, 4.8865e-04, -3.6167e-05, 1.1576e-06, -2.6717e-09),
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
