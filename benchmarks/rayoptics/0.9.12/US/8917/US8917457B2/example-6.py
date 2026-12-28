"""US8917457B2/example-6: miniature camera lens, 6 elements, 4.677 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 4.677 / 2
HALF_FIELD = 37.583

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.612, 0.303, (1.5447, 56.15)),  # 1
    (-8.227, 0.223, None),
    (4.988, 0.406, (1.5447, 56.15)),
    (-73.606, 0.035, None),
    (0.0, 0.02, None),  # 5: stop
    (2.105, 0.14, (1.632, 23.41)),
    (1.333, 0.952, None),
    (60.032, 0.26, (1.5447, 56.15)),
    (-15.762, 0.231, None),
    (-6.416, 1.095, (1.5447, 56.15)),  # 10
    (-1.723, 1.079, None),
    (-1.639, 0.1, (1.5447, 56.15)),
    (116.008, 0.751, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.104, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-20.204, -3.4955e-02, 5.2263e-03, 3.0448e-03, -3.3055e-05, 3.214e-05, -1.5426e-05, 0.0),
    2: (7.6847, 5.0785e-03, 3.9891e-03, -1.0573e-03, 1.2837e-03, 2.1157e-04, -9.3954e-05, 0.0),
    3: (13.756, 9.3328e-02, -2.9089e-02, 1.5944e-03, 7.7804e-03, -6.8442e-03, 2.5451e-03, 0.0),
    4: (-21.318, 6.5374e-02, -6.1064e-02, 7.2735e-03, 3.4357e-02, -2.5005e-02, 6.2994e-03, 0.0),
    6: (-17.394, -7.8919e-02, 6.692e-02, -5.4565e-02, 4.3076e-02, -1.088e-02, -3.1093e-03, 0.0),
    7: (-7.0055, -1.7975e-02, 5.5494e-02, -1.9592e-02, -1.1186e-03, 2.3168e-02, -1.8732e-02, 4.7701e-03),
    8: (-8202000000000000.0, -1.02e-01, 2.4898e-02, -4.0603e-02, -2.8391e-03, 6.1862e-03, 8.1062e-04, 0.0),
    9: (30.0, -1.1381e-01, 6.5209e-02, -4.2908e-02, 5.6053e-04, 8.2644e-03, -1.7757e-03, 0.0),
    10: (4.256, -5.4578e-02, 4.1312e-02, -4.2704e-03, -2.6592e-03, 8.8542e-04, -8.4898e-05, 0.0),
    11: (-2.9915, -5.5756e-02, 1.4431e-02, -3.4527e-03, 8.5973e-04, 2.3008e-05, -2.2992e-05, 0.0),
    12: (-2.5186, -2.823e-02, 2.5011e-03, 7.2549e-04, -2.6539e-04, 2.9068e-05, -4.7175e-07, 0.0),
    13: (625.55, -1.8424e-02, 7.5664e-04, 5.1508e-05, -1.3058e-05, -1.3096e-06, 2.3072e-07, 0.0),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
