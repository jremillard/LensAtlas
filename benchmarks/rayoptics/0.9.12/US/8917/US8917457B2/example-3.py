"""US8917457B2/example-3: miniature camera lens, 5 elements, 4.514 mm, f/2.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3  # not given in the patent
EPD = 4.514 / 2.81
HALF_FIELD = 38.845

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.41, 0.456, (1.5447, 56.15)),  # 1
    (10.0, 0.055, None),
    (0.0, 0.06, None),  # 3: stop
    (4.97, 0.101, (1.632, 23.41)),
    (2.1, 0.573, None),  # 5
    (-4.602, 0.679, (1.5447, 56.15)),
    (-2.249, 0.309, None),
    (-1.097, 0.558, (1.5447, 56.15)),
    (-1.012, 0.988, None),
    (-3.92, 0.151, (1.5447, 56.15)),  # 10
    (3.44, 0.925, None),
    (0.0, 0.145, (1.51633, 64.14)),
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.1862, -2.6373e-02, -3.7904e-02, 7.6044e-03, -3.6277e-02, 4.8617e-02, -7.4729e-02),
    2: (-50.0, 3.0971e-02, 5.9684e-04, 8.0563e-02, -9.6559e-02, 3.0944e-02, 1.0028e-01),
    4: (13.839, -2.761e-02, 6.0322e-02, -1.2309e-01, 1.0005e-01, -6.2515e-02, -7.3769e-02),
    5: (-1.2066, 4.5407e-02, 9.3364e-02, -1.8448e-02, -6.2809e-02, 1.1871e-01, -1.2456e-02),
    6: (17.748, -1.2819e-02, -3.9045e-02, 5.5413e-02, -8.3289e-03, -4.4816e-02, 4.303e-02),
    7: (0.18331, -7.1773e-03, -4.0389e-02, 1.6968e-02, 1.7457e-05, -1.6744e-02, 8.42e-03),
    8: (-0.58658, 2.4134e-02, 3.8271e-02, 7.4975e-03, -1.0439e-02, -2.1564e-03, 2.9975e-03),
    9: (-2.5007, -1.1156e-01, 6.5299e-02, -1.2934e-04, -2.6948e-03, -4.2331e-04, 1.6432e-04),
    10: (-53.031, -3.4571e-02, 2.3977e-03, 5.5234e-04, -3.8017e-05, -5.3784e-06, 4.5227e-07),
    11: (-16.695, -3.787e-02, 5.5314e-03, -1.1633e-03, 1.8755e-04, -1.8507e-05, 8.2874e-07),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
