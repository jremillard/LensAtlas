"""US11215791B2/example-10: wide-angle lens, 6 elements, 2.71 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.71 / 2
HALF_FIELD = 59.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-350.0, 0.35, (1.535, 55.66)),  # 1
    (15.9707, 0.62, None),
    (0.0, 0.025, None),  # 3: stop
    (3.6263, 0.29, (1.661, 20.37)),
    (3.3652, 0.1, None),  # 5
    (90.7925, 0.7, (1.535, 55.66)),
    (-1.7705, 0.02, None),
    (2.5844, 0.3, (1.661, 20.37)),
    (1.986, 0.4, None),
    (-3.1337, 1.0, (1.535, 55.66)),  # 10
    (-0.9242, 0.02, None),
    (1.921, 0.555, (1.661, 20.37)),
    (0.7764, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.6156, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 8.289871e-02, -2.574689e-02, 4.445651e-03, 1.869601e-03, -1.461952e-03, 1.434937e-04, 0.0, 0.0, 0.0),
    2: (0.0, 1.229968e-01, -2.688878e-02, -8.139966e-02, 1.556494e-01, -1.315788e-01, 4.925619e-02, -6.725895e-03, 0.0, 0.0),
    4: (0.0, -5.517647e-02, -1.986867e-01, 8.9876e-01, -3.069752e+00, 4.904407e+00, -3.222022e+00, 0.0, 0.0, 0.0),
    5: (0.0, -4.483239e-02, -9.413024e-02, -4.335578e-02, 4.808339e-01, -1.102315e+00, 1.06599e+00, -4.07857e-01, 0.0, 0.0),
    6: (0.0, -2.081083e-02, -8.755165e-02, 2.851496e-02, 1.726732e-01, -1.480346e-01, 4.050571e-02, 0.0, 0.0, 0.0),
    7: (-0.01297166, -5.539486e-02, 5.616382e-03, 2.316938e-02, -5.486146e-02, 3.259247e-02, 7.411783e-02, -1.097465e-01, 4.558696e-02, 0.0),
    8: (0.0, -9.519902e-02, -2.771095e-02, 5.365992e-02, -2.72934e-02, 2.712696e-02, -3.547281e-02, 1.994215e-02, -4.068833e-03, 0.0),
    9: (0.0, -6.144185e-02, -7.58986e-02, 9.033326e-02, -3.900802e-02, -4.325189e-04, 6.399747e-03, -2.245814e-03, 2.54134e-04, 0.0),
    10: (0.0, 1.129504e-01, -8.418503e-02, 6.03093e-02, -2.206682e-02, 4.575004e-03, -7.462831e-04, 1.090543e-04, -7.989216e-06, 1e-08),
    11: (-3.5299, -2.299903e-02, -6.700347e-02, 1.175743e-01, -1.08216e-01, 6.298056e-02, -2.15487e-02, 4.182209e-03, -4.282996e-04, 1.802433e-05),
    12: (-0.4500298, -1.417029e-01, 3.642197e-02, -1.832544e-02, 8.507221e-03, -2.670129e-03, 5.335211e-04, -7.196229e-05, 6.926197e-06, -3.559254e-07),
    13: (-4.312506, -2.361352e-02, -1.379781e-02, 1.285532e-02, -5.707787e-03, 1.591461e-03, -2.871504e-04, 3.236807e-05, -2.068651e-06, 5.727447e-08),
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
