"""US11675161B2/embodiment-4: telephoto lens, 5 elements, 30 mm, f/3. RayOptics 0.9.12.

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
EPD = 30 / 3
HALF_FIELD = 5.54

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (6.026, 3.142, (1.5439, 55.95)),
    (-89.169, 3.133, None),
    (-10.591, 1.115, (1.5251, 56.24)),
    (-4.109, 0.0, None),  # 5
    (-4.109, 1.206, (1.6614, 20.41)),
    (77.925, 0.895, None),
    (-21.103, 2.65, (1.544, 56.04)),
    (6.433, 3.3, None),
    (11.285, 2.8, (1.6614, 20.41)),  # 10
    (-39.461, 6.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.43724, 1.3961e-04, 2.3651e-06, 6.2005e-08, 8.8724e-10, 3.1947e-11, -8.7008e-13, -3.5625e-14, -2.9153e-16, 9.6543e-17),
    3: (5.9477, 1.0358e-04, 1.7026e-06, 1.8204e-08, -2.23e-09, -2.7295e-11, 6.9317e-13, 7.3007e-14, 2.5173e-15, -1.1298e-16),
    4: (-9.8797, 8.7185e-04, 4.8501e-05, -2.0825e-07, -1.4259e-07, -5.5702e-09, 2.1283e-10, 4.6758e-11, 6.0155e-13, -1.6705e-13),
    5: (-0.49602, 4.4708e-03, 6.2394e-05, -6.955e-06, 1.0745e-07, 4.3503e-08, 2.0837e-09, -7.888e-10, -8.8086e-11, 9.2811e-12),
    6: (-0.49602, 4.4708e-03, 6.2394e-05, -6.955e-06, 1.0745e-07, 4.3503e-08, 2.0837e-09, -7.888e-10, -8.8086e-11, 9.2811e-12),
    7: (42.906, 2.939e-03, 3.1496e-04, 2.9038e-05, 3.3859e-06, 3.493e-07, 4.0913e-08, 4.3568e-09, 7.6746e-10, 8.0801e-11),
    8: (57.462, -1.7874e-03, 2.5299e-04, 5.1993e-05, 3.4145e-06, 1.3298e-07, 1.1532e-08, 2.3016e-09, 3.1246e-10, -2.5809e-11),
    9: (-2.8555, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-11.101, 1.7742e-03, -2.7959e-05, 3.5145e-07, -4.8891e-08, 4.59e-09, 6.9129e-10, -2.5851e-13, 2.5702e-12, -4.9503e-13),
    11: (-32.726, 4.3432e-04, 6.2792e-05, -5.0482e-06, -2.5652e-08, 2.0563e-08, 1.6373e-09, -1.1317e-10, 1.2276e-11, -1.2536e-12),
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
