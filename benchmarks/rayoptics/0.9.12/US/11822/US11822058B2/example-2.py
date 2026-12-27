"""US11822058B2/example-2: wide-angle lens, 6 elements, 1.56 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.56 / 2.44
HALF_FIELD = 74.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2827, (1.544, 55.93)),  # 1
    (0.8571, 0.4966, None),
    (26.5181, 0.23, (1.671, 19.24)),
    (-9.412, 0.0254, None),
    (-36.5464, 0.3657, (1.535, 55.69)),  # 5
    (-1.1886, -0.0893, None),
    (0.0, 0.1093, None),  # 7: stop
    (1.6726, 0.5149, (1.544, 55.93)),
    (-1.7248, 0.1312, None),
    (-1.6775, 0.254, (1.661, 20.37)),  # 10
    (9.262, 0.3515, None),
    (1.8169, 0.5994, (1.535, 55.69)),
    (1.8742, 0.2, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.6112, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 2.392219e-02, -4.430133e-03, 4.844066e-03, -1.563823e-03, -4.211635e-03, 3.536781e-03, -6.913156e-04),
    2: (0.0, 1.036358e-01, 8.785458e-01, -2.484113e+00, 2.651993e+00, 1.951556e+01, -3.956064e+01, -1.770514e+01),
    3: (0.0, -8.532409e-01, -2.199725e+00, 7.175694e+00, -1.25571e+01, -2.046596e+01, 1.071776e+02, -2.731939e+00),
    4: (0.0, -4.660641e-01, -5.402284e-01, -1.790582e-01, 2.160778e+01, -6.356835e+01, -2.485835e+01, 2.807331e+02),
    5: (0.0, 4.617597e-01, 3.591807e-01, -1.340957e+00, -1.767355e+00, 6.41188e+00, -6.857459e+00, 7.080177e+00),
    6: (0.0, 9.119539e-02, -8.614276e-02, 1.360568e+00, -4.040194e+00, -1.117594e+00, -4.908893e-01, 1.605611e+01),
    8: (0.0, -4.430769e-02, 8.80029e-02, -6.29943e-01, 8.302111e-01, -4.055238e-01, 2.336965e-01, -2.722468e+00),
    9: (0.0, -2.027804e-01, 2.13544e-01, 3.012335e-01, -3.408574e-01, 2.602568e-01, 1.002598e-01, -9.60467e-01),
    10: (0.0, -1.147122e-01, 6.556013e-02, -3.292123e-01, 1.169337e+00, -7.4896e-01, -6.070228e-01, 1.158893e+00),
    11: (0.0, 1.652743e-01, 1.288818e-01, -1.335148e-01, -9.452518e-02, -3.138005e-02, 1.71643e-01, 1.306156e-02),
    12: (0.0, -3.173237e-01, 1.984801e-01, -1.030667e-01, 6.104696e-02, -3.850738e-02, 3.421267e-03, 3.191152e-03),
    13: (0.0, -2.557944e-01, 9.387192e-02, -3.001033e-02, 6.034214e-03, -1.893832e-03, 3.579695e-05, 4.920929e-05),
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
