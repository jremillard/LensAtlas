"""US9383560B2/example-5: camera lens, 16 elements, 1 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1 / 1.6
HALF_FIELD = 35.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.306, 0.2491, (1.491, 57.58)),  # 1: stop
    (3.7513, 0.5951, None),
    (3.8621, 0.1401, (1.618, 63.33)),
    (1.786, 0.9724, None),
    (-3.5515, 0.1193, (1.72342, 37.95)),  # 5
    (3.6996, 0.2984, None),
    (10.3538, 0.3024, (1.64769, 33.79)),
    (-17.0509, 1.9305, None),
    (-26.8254, 0.3461, (1.7725, 49.6)),
    (-4.8745, 0.0326, None),  # 10
    (4.0359, 0.349, (1.7725, 49.6)),
    (18.2417, 0.5097, None),
    (4.1521, 0.4219, (1.7859, 44.2)),
    (-6.2349, 0.1099, (1.60342, 38.03)),
    (5.6822, 0.7146, None),  # 15
    (-7.4562, 0.105, (1.58913, 61.14)),
    (3.7502, 1.4314, None),
    (3.4233, 0.0609, (1.80518, 25.42)),
    (2.2745, 0.0811, None),
    (6.0032, 0.1887, (1.7725, 49.6)),  # 20
    (-4.1304, 0.1058, None),
    (-1.703, 0.0919, (1.7552, 27.51)),
    (2.5889, 0.3518, (1.618, 63.33)),
    (-2.662, 0.3422, None),
    (10.9709, 0.252, (1.497, 81.54)),  # 25
    (-5.4696, 0.0155, None),
    (14.6659, 0.2229, (1.69895, 30.13)),
    (-7.5116, 0.0497, None),
    (6.3763, 0.3097, (1.713, 53.87)),
    (-5.2234, 0.8277, None),  # 30
    (0.0, 1.5047, (1.51633, 64.14)),
    (0.0, 0.000147, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A15
    1: (-5.44291, 5.88157e-03, 3.68904e-04, -8.38742e-04, -1.95828e-04, 3.92245e-05, 1.13939e-05, -1.41814e-06, -1.82288e-06, -8.56606e-07, -1.80468e-07, 2.13628e-08, 3.71653e-09),
    2: (-2.79882, 1.2346e-04, -1.32558e-03, -9.18466e-04, -2.92573e-04, 1.37372e-05, 1.95271e-05, 2.09915e-06, 9.9961e-07, -5.62218e-07, -5.59049e-09, 7.38582e-09, -1.16527e-08),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
# From surface 30, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[29:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
