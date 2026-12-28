"""US11169363B2/example-6: miniature camera lens, 7 elements, 3.95 mm, f/1.95. RayOptics 0.9.12.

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
EPD = 3.95 / 1.95
HALF_FIELD = 39.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.0861, 0.23, (1.544, 55.57)),  # 1
    (4.3823, 0.215, None),
    (0.0, -0.18, None),  # 3: stop
    (4.4953, 0.5288, (1.544, 55.57)),
    (-11.2194, 0.03, None),  # 5
    (4.2014, 0.23, (1.671, 19.24)),
    (2.563, 0.5996, None),
    (8.8589, 0.23, (1.635, 23.97)),
    (6.4305, 0.2576, None),
    (-2.2858, 0.4867, (1.544, 55.57)),  # 10
    (-1.1791, 0.03, None),
    (16.7895, 0.3914, (1.65, 21.54)),
    (4.0767, 0.3021, None),
    (2.0103, 0.4216, (1.544, 55.57)),
    (1.1612, 0.5, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3508, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.32557, -7.607523e-02, -1.115202e-01, 9.944236e-02, -8.10595e-02, 4.868705e-02, -1.107029e-02, 0.0),
    2: (10.21003, 5.511755e-02, -1.675738e-01, 5.919443e-02, -7.097763e-02, 7.689552e-02, -2.470556e-02, 0.0),
    4: (1.682178, 2.242776e-01, -1.150034e-01, 5.470542e-02, -3.08872e-02, 1.448619e-02, 0.0, 0.0),
    5: (-90.0, -1.264395e-01, 3.143241e-01, -3.234696e-01, 1.674358e-01, -3.737757e-02, 2.319833e-03, 0.0),
    6: (-90.0, -1.219037e-01, 3.035222e-01, -2.935915e-01, 7.662877e-02, 8.243988e-02, -4.797004e-02, 0.0),
    7: (-23.78685, 3.910358e-02, 2.438919e-02, 3.943383e-02, -5.938673e-02, 5.431486e-02, -8.145185e-03, 0.0),
    8: (-90.0, -2.146212e-01, 2.082477e-01, -4.513044e-01, 4.246218e-01, -2.195569e-01, -2.395769e-03, 4.591035e-02),
    9: (-90.0, -2.144783e-01, 1.47328e-01, -1.153498e-01, -3.602785e-02, 8.64803e-02, -5.083694e-02, 1.544486e-02),
    10: (1.326598, -2.727261e-01, 2.77395e-01, -1.588187e-01, 9.043903e-02, -2.116251e-02, 0.0, 0.0),
    11: (-0.5740041, -1.116849e-01, 3.124029e-01, -5.663949e-01, 6.061716e-01, -3.366827e-01, 9.876395e-02, -1.239195e-02),
    12: (-90.0, 8.980753e-02, -1.74557e-01, 1.269481e-01, -5.027263e-02, 8.130762e-03, 5.043684e-06, -7.74942e-05),
    13: (1.164227, 6.465098e-04, -1.20519e-01, 1.045154e-01, -4.761044e-02, 1.177519e-02, -1.485512e-03, 7.497118e-05),
    14: (-0.4094812, -3.757027e-01, 1.628997e-01, -5.634371e-02, 1.698676e-02, -3.505843e-03, 3.972126e-04, -1.856056e-05),
    15: (-3.91543, -1.976467e-01, 1.080665e-01, -4.139728e-02, 1.043266e-02, -1.595351e-03, 1.323435e-04, -4.547186e-06),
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
