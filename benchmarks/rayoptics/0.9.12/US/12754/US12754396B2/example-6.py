"""US12754396B2/example-6: wide-angle lens, 17 elements, 24.254 mm, f/2.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 24.254 / 2.57
HALF_FIELD = 49.1591

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.7288, 1.9994, (1.717, 47.9)),  # 1
    (17.9975, 5.0223, None),
    (27.5285, 1.5251, (1.55332, 71.7)),
    (17.2868, 8.9464, None),
    (-207.5166, 2.3318, (1.497, 81.6)),  # 5
    (24.0131, 0.01, (1.56732, 42.8)),
    (24.0131, 7.6895, (1.834, 37.3)),
    (-370.137, 7.7419, None),
    (-35.5096, 2.747, (1.92119, 24)),
    (79.6626, 0.3146, None),  # 10
    (32.8168, 8.4621, (1.81055, 41.1)),
    (-98.4336, 1.5566, None),
    (0.0, 1.0, None),  # 13: stop
    (45.3073, 1.5, (1.8061, 40.7)),
    (25.6459, 0.01, (1.56732, 42.8)),  # 15
    (25.6459, 6.9478, (1.55032, 75.5)),
    (-21.7239, 0.6247, None),
    (57.5634, 3.0174, (1.98612, 16.5)),
    (720.4919, 0.6405, None),
    (-1012.6856, 1.5664, (1.68948, 31)),  # 20
    (24.3856, 8.7034, None),
    (95.2172, 7.0487, (1.497, 81.6)),
    (-28.9091, 2.9657, None),
    (-83.3333, 2.5773, (1.6727, 32.2)),
    (435.6451, 3.1778, None),  # 25
    (-57.4624, 1.5338, (1.77047, 29.7)),
    (49.7518, 0.01, (1.56732, 42.8)),
    (49.7518, 6.6542, (1.55332, 71.7)),
    (-47.3146, 15.8, None),
    (0.0, 1.8, (1.5168, 64.2)),  # 30
    (0.0, 1.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 4.61133e-05, -2.78762e-07, 8.84106e-10, -1.32897e-12, 0.0),
    4: (0.0, 3.61281e-05, -3.30742e-07, 3.68318e-10, 1.29978e-12, -9.28779e-15),
    11: (0.0, 1.0521e-05, 4.74583e-08, -2.1298e-11, -2.41604e-12, 7.15596e-15),
    12: (0.0, 4.05048e-05, 7.537e-08, 6.86741e-10, -5.86445e-12, 1.08705e-14),
    20: (0.0, -2.22411e-05, 2.20881e-07, -1.24239e-09, 2.8371e-12, 0.0),
    21: (0.0, -2.28049e-05, 2.11857e-07, -1.20427e-09, 2.64812e-12, 0.0),
    29: (0.0, 1.69445e-05, 3.03606e-09, -1.54491e-13, -1.87715e-14, 0.0),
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
# From surface 29, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
