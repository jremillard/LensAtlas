"""US11619805B2/embodiment-2: miniature camera lens, 6 elements, 5.46 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 5.46 / 1.9
HALF_FIELD = 39.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.546, None),  # 1: stop
    (1.975, 0.836, (1.5444, 55.82)),
    (7.391, 0.102, None),
    (5.115, 0.25, (1.67, 19.39)),
    (3.186, 0.611, None),  # 5
    (35.464, 0.342, (1.5835, 30.27)),
    (23.458, 0.34, None),
    (-10.546, 0.705, (1.5661, 37.71)),
    (-10.386, 0.08, None),
    (5.342, 0.494, (1.67, 19.39)),  # 10
    (10.51, 0.648, None),
    (3.261, 0.9, (1.5346, 55.69)),
    (1.778, 0.6, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.379, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.80273, 6.2272e-03, 4.9519e-02, -1.2861e-01, 1.9606e-01, -1.8144e-01, 1.0452e-01, -3.6998e-02, 7.4317e-03, -6.6315e-04),
    3: (0.0, -5.3088e-02, 6.1537e-02, -8.4768e-02, 1.0991e-01, -1.0064e-01, 5.6808e-02, -1.8552e-02, 3.0991e-03, -1.9574e-04),
    4: (0.0, -6.3894e-02, 2.4318e-02, 1.3018e-01, -3.1584e-01, 4.2198e-01, -3.5571e-01, 1.8467e-01, -5.3339e-02, 6.5207e-03),
    5: (0.0, -3.5054e-02, 1.1782e-01, -2.955e-01, 6.7895e-01, -9.6764e-01, 8.6145e-01, -4.7354e-01, 1.506e-01, -2.1381e-02),
    6: (0.0, -9.6992e-02, 1.0686e-01, -3.0635e-01, 5.9211e-01, -7.4934e-01, 5.9623e-01, -2.863e-01, 7.615e-02, -8.6546e-03),
    7: (0.0, -1.0356e-01, 1.2527e-03, 1.4749e-01, -3.2985e-01, 3.8615e-01, -2.7018e-01, 1.1367e-01, -2.6443e-02, 2.6032e-03),
    8: (0.0, -1.1298e-01, 7.4742e-02, -2.9097e-02, 2.0174e-02, -1.4349e-02, 6.2169e-03, -1.5252e-03, 1.9566e-04, -1.0121e-05),
    9: (0.0, -3.9197e-01, 5.5737e-01, -4.9712e-01, 2.9737e-01, -1.1744e-01, 2.9916e-02, -4.6972e-03, 4.1114e-04, -1.5272e-05),
    10: (0.0, -3.1545e-01, 4.8788e-01, -4.4655e-01, 2.5991e-01, -1.0017e-01, 2.547e-02, -4.1102e-03, 3.8092e-04, -1.5398e-05),
    11: (0.0, -5.8325e-02, 8.0208e-02, -6.3584e-02, 2.9028e-02, -8.3331e-03, 1.5286e-03, -1.7383e-04, 1.1145e-05, -3.0713e-07),
    12: (-1.0, -1.3075e-01, 5.6906e-02, -2.02e-02, 4.8788e-03, -7.4415e-04, 7.081e-05, -4.0915e-06, 1.3173e-07, -1.8173e-09),
    13: (-5.2855, -4.4619e-02, 1.5464e-02, -4.2819e-03, 8.1072e-04, -1.0511e-04, 9.1241e-06, -4.9915e-07, 1.5377e-08, -2.0206e-10),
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
