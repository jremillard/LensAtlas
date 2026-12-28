"""US11262539B2/embodiment-3: miniature camera lens, 6 elements, 4.052 mm, f/2. RayOptics 0.9.12.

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
EPD = 4.052 / 2
HALF_FIELD = 40.915

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.213, None),  # 1: stop
    (1.988, 0.313, (1.568, 68.68)),
    (3.98, 0.092, None),
    (5.073, 0.526, (2.077, 46.91)),
    (18.2, 0.042, None),  # 5
    (5.814, 0.214, (1.684, 24.09)),
    (2.487, 0.288, None),
    (16.999, 0.256, (2.077, 69.13)),
    (-12.09, 0.505, None),
    (-2.795, 0.426, (1.687, 68.03)),  # 10
    (-6.704, 0.371, None),
    (1.918, 0.921, (1.493, 69.13)),
    (1.622, 0.414, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.408, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.11711, -1.1345097e-02, -3.210117e-03, -2.0047221e-02, 8.960162e-03, -1.2058837e-02, 4.54551e-03, -1.147326e-03),
    3: (8.54, -2.1323086e-02, -4.4405248e-02, 3.8822052e-02, 7.085918e-03, -1.1998494e-02, 3.421656e-03, -3.501477e-03),
    4: (2.087, 1.6882513e-02, -3.1461528e-02, 8.188973e-03, 4.1106853e-02, -2.6177099e-02, -9.66185e-04, 1.815212e-03),
    5: (-213.4, -2.7130197e-02, 1.6346552e-02, -1.3241107e-01, 7.1397985e-02, 1.5483618e-02, -1.3369177e-02, 8.96509e-04),
    6: (1.8103, -1.2735277e-01, 5.763394e-03, -4.0266008e-02, -3.4405442e-02, 8.6950011e-02, -3.202837e-02, 2.226056e-03),
    7: (-5.8327, -8.330186e-03, 5.1147305e-02, -1.1352123e-01, 1.9703999e-01, -1.3083232e-01, 3.1293597e-02, 6.16615e-04),
    8: (53.382, -1.161115e-03, -2.832889e-02, 6.6263492e-02, -5.2904652e-02, 4.04191e-04, 2.5956075e-02, -1.0424266e-02),
    9: (-1271.8, 1.2083469e-02, -6.8732563e-02, 1.2450545e-01, -9.9568542e-02, 4.1321513e-02, -6.402926e-03, 1.50746e-04),
    10: (-39.854, 1.2554036e-01, -2.8043417e-01, 3.9731226e-01, -4.3761897e-01, 3.0463676e-01, -1.1619451e-01, 1.790824e-02),
    11: (-22.67, -8.5462742e-02, 2.1248258e-01, -2.6302454e-01, 1.7463622e-01, -6.5155252e-02, 1.27e-02, -1e-03),
    12: (-16.075, -8.5462742e-02, 3.1357222e-02, -3.207973e-03, 2.20662e-05, 4.2e-05, 1.99e-06, -1.04e-06),
    13: (-4.6461, -1.3539546e-01, 1.5422372e-02, -2.71633e-03, 1.868e-04, 3.26e-06, -6.38e-07, 2.95e-10),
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
