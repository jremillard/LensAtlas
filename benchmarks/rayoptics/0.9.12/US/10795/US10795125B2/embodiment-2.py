"""US10795125B2/embodiment-2: miniature camera lens, 7 elements, 4.07 mm, f/1.78. RayOptics 0.9.12.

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
EPD = 4.07 / 1.78
HALF_FIELD = 40.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.324, None),  # 1: stop
    (2.082777974, 0.572, (1.5441, 56.12)),
    (6.648839675, 0.054, None),
    (4.019102889, 0.354, (1.651, 21.51)),
    (3.033817055, 0.505, None),  # 5
    (-4.799153045, 0.211, (1.8834, 22.41)),
    (-7.098663003, 0.036, None),
    (7.908680474, 0.432, (1.5441, 56.12)),
    (1357.103727, 0.536, None),
    (-36.08189156, 0.834, (1.5441, 56.12)),  # 10
    (-1.098781598, 0.031, None),
    (-5.971417006, 0.316, (1.7653, 26.15)),
    (-8.690601842, 0.283, None),
    (-7.120124664, 0.299, (1.5352, 56.12)),
    (1.258077613, 0.6, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.359, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.081047, 1.111e-02, 5.8337e-03, -1.8705e-03, 1.3042e-03, 1.638e-03, 4.5823e-04, -7.9966e-04),
    3: (-100.0, -6.5106e-03, 7.4136e-04, 4.6784e-03, -8.2149e-04, -3.8439e-03, -6.4408e-04, 1.3626e-03),
    4: (-23.253, -2.7458e-02, -6.1496e-03, 3.1441e-03, -3.5968e-03, 1.1207e-03, -1.4894e-04, 1.2439e-03),
    5: (-4.4612, -7.5581e-03, -1.4231e-02, -6.409e-04, -7.2906e-04, 3.9582e-04, -5.2884e-04, 2.7256e-03),
    6: (16.342, -5.0322e-03, -4.1639e-02, -2.3078e-02, 2.4598e-03, 6.2617e-03, -3.4411e-03, 3.4384e-03),
    7: (23.268, -8.2267e-03, -3.5702e-02, -4.9278e-03, 5.7174e-03, 4.0657e-03, 6.8119e-04, -1.8967e-03),
    8: (6.3891, -6.2551e-02, 1.0674e-02, 3.1093e-03, -4.5816e-04, -1.8187e-04, 7.1596e-05, -8.0823e-05),
    9: (100.0, -6.2324e-02, 2.8381e-03, -1.2425e-04, -9.9585e-04, -2.2969e-04, 1.667e-04, 1.3818e-04),
    10: (90.456, -3.0166e-02, 2.0485e-03, 1.8809e-03, -1.2229e-03, -1.3697e-04, 3.2664e-05, 9.7551e-06),
    11: (-3.8139, -5.504e-02, 1.8706e-02, -2.5358e-04, -1.9977e-04, -4.6124e-05, 2.7078e-06, -3.0116e-06),
    12: (2.3449, -1.279e-02, 1.8348e-04, 1.2005e-04, 1.0442e-05, 2.4873e-06, 5.9476e-07, -4.3562e-08),
    13: (-25.964, -1.0989e-02, 1.6525e-04, 3.4365e-05, 3.7142e-06, -7.8629e-07, -1.557e-08, 7.5075e-08),
    14: (1.6029, -5.4467e-03, 2.3319e-03, 1.3497e-05, -1.3699e-05, -7.4273e-07, 3.089e-09, 4.794e-09),
    15: (-7.1878, -2.0909e-02, 3.7736e-03, -4.6959e-04, 2.0774e-05, 8.4987e-07, -9.5615e-09, -6.9491e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
