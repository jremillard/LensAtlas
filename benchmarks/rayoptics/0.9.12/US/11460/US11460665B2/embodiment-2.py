"""US11460665B2/embodiment-2: miniature camera lens, 7 elements, 5.99 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 5.99 / 1.9
HALF_FIELD = 35.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.226, None),  # 1: stop
    (3.206, 0.62, (1.5439, 55.95)),
    (5.851, 0.359, None),
    (4.398, 0.763, (1.5439, 55.95)),
    (-4.018, 0.055, None),  # 5
    (-5.359, 0.23, (1.9515, 29.83)),
    (22.929, 0.305, None),
    (-537.686, 0.307, (1.651, 21.51)),
    (-537.823, 0.885, None),
    (-4.806, 0.681, (1.615, 25.92)),  # 10
    (-14.638, 0.035, None),
    (2.707, 1.199, (1.9515, 29.83)),
    (4.602, 1.081, None),
    (-6.822, 0.397, (1.651, 21.51)),
    (6.822, 0.059, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.623, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.1918e-02, -3.4713e-03, 7.3843e-04, -1.3343e-03, 2.88e-04, 4.0709e-05, -1.621e-05),
    3: (0.0, -3.1627e-02, -3.6603e-03, 9.4663e-04, -6.1409e-04, 5.0556e-04, -1.2143e-04, 4.7162e-06),
    4: (0.0, -2.7272e-02, -7.0652e-03, 1.7656e-03, 1.8633e-03, -3.6988e-04, -2.6809e-05, 2.3664e-06),
    5: (0.0, -3.5365e-03, -1.7175e-03, 4.6449e-04, -7.3579e-05, 1.1127e-04, 3.3443e-05, -1.6337e-05),
    6: (0.0, 7.9136e-03, -1.0739e-02, 2.2042e-02, -2.441e-02, 1.2794e-02, -3.1531e-03, 3.0033e-04),
    7: (0.0, 8.0859e-04, -3.0369e-02, 4.3723e-02, -3.7039e-02, 1.7555e-02, -4.1597e-03, 3.8219e-04),
    8: (0.0, -5.7198e-04, -6.6075e-02, 5.312e-02, -1.7626e-02, 2.5615e-03, 1.614e-05, -4.9915e-05),
    9: (0.0, 2.1038e-02, -5.7536e-02, 4.1607e-02, -1.3695e-02, 2.5078e-03, -3.1775e-04, 2.4736e-05),
    10: (0.0, 8.5393e-02, -5.6884e-02, 2.5971e-02, -8.5572e-03, 1.9023e-03, -2.4579e-04, 1.3444e-05),
    11: (0.0, -1.5115e-02, -1.9016e-02, 1.4756e-02, -6.1803e-03, 1.5285e-03, -1.9952e-04, 1.0465e-05),
    12: (-2.1647, -3.8615e-02, 6.2529e-03, -1.7038e-03, -5.4302e-05, 1.2258e-04, -2.2017e-05, 1.2166e-06),
    13: (0.0, 1.0963e-02, -1.1988e-02, 3.1258e-03, -4.8802e-04, 4.6544e-05, -2.5203e-06, 5.8379e-08),
    14: (0.0, -1.5233e-02, 5.3142e-04, 1.8753e-03, -5.544e-04, 7.0309e-05, -4.3305e-06, 1.0524e-07),
    15: (0.0, -2.8715e-02, 3.6236e-03, -1.767e-04, -3.498e-05, 6.4708e-06, -3.9545e-07, 8.4384e-09),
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
