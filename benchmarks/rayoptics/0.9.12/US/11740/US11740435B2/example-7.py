"""US11740435B2/example-7: miniature camera lens, 9 elements, 5.54 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 5.54 / 1.9
HALF_FIELD = 39.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.471, 0.531, (1.5443, 55.9)),  # 1: stop
    (2.437, 0.071, None),
    (2.518, 0.617, (1.5443, 55.9)),
    (-201.144, 0.03, None),
    (7.811, 0.25, (1.6707, 19.2)),  # 5
    (3.441, 0.467, None),
    (21.17, 0.364, (1.5443, 55.9)),
    (15.003, 0.056, None),
    (29.389, 0.409, (1.5443, 55.9)),
    (18.607, 0.205, None),  # 10
    (-13.419, 0.306, (1.5443, 55.9)),
    (-6.256, 0.048, None),
    (1578.862, 0.532, (1.5443, 55.9)),
    (-10.793, 0.236, None),
    (4.631, 0.449, (1.6707, 19.2)),  # 15
    (4.775, 0.387, None),
    (4.181, 0.981, (1.5443, 55.9)),
    (2.166, 0.35, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.702, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.7418, 6.963e-04, 5.293e-03, -7.942e-03, 6.889e-03, -3.466e-03, 8.377e-04, -8.642e-05),
    2: (-2.45, -2.889e-02, -8.379e-03, 4.542e-05, 1.236e-03, -3.937e-04, 6.135e-04, -1.806e-04),
    3: (-0.0269, -4.556e-02, -1.392e-02, 2.233e-03, 4.614e-04, 1.815e-03, -3.249e-04, -2.937e-05),
    4: (0.0, 4.538e-03, -8.326e-03, 1.217e-03, 3.783e-03, -2.064e-03, 3.86e-04, 5.605e-05),
    5: (-15.32, 2.754e-04, 6.856e-03, -8.328e-03, 4.641e-03, -3.729e-03, 1.737e-03, -2.93e-04),
    6: (-1.903, -1.648e-03, 1.176e-02, -7.317e-03, -9.97e-06, 7.541e-04, 2.26e-04, -1.65e-04),
    7: (129.5, -2.022e-02, -1.586e-02, 9.078e-03, -3.791e-03, -1.433e-03, 1.354e-03, -3.227e-04),
    8: (0.0, -4.709e-02, -1.259e-02, 1.553e-06, 2.229e-04, 7.393e-04, -1.781e-04, -1.093e-05),
    9: (0.0, -6.289e-02, 2.449e-03, 9.455e-04, 2.136e-03, -4.668e-04, 6.957e-05, -2.608e-05),
    10: (0.0, -4.838e-02, -1.222e-02, 1.664e-02, -7.757e-03, 1.979e-03, -2.557e-04, 1.656e-05),
    11: (0.0, -5.086e-02, 2.77e-03, -4.523e-04, 1.859e-03, -4.672e-04, 5.513e-05, -2.489e-06),
    12: (0.0, -3.423e-02, -1.134e-02, 1.832e-02, -7.727e-03, 1.775e-03, -2.401e-04, 1.812e-05),
    13: (0.0, 1.718e-02, -1.921e-02, 7.921e-03, -2.452e-03, 4.826e-04, -6.31e-05, 2.32e-06),
    14: (0.0, 2.101e-02, -1.302e-02, 3.754e-04, 1.125e-03, -2.792e-04, 2.231e-05, -4.127e-07),
    15: (0.0, 3.19e-03, -2.184e-02, 7.977e-03, -1.855e-03, 2.748e-04, -2.218e-05, 6.684e-07),
    16: (-0.6934, -9.917e-03, -1.222e-02, 4.382e-03, -8.289e-04, 9.128e-05, -5.331e-06, 1.197e-07),
    17: (-21.61, -5.232e-02, -3.1e-03, 3.664e-03, -6.162e-04, 4.657e-05, -1.649e-06, 2.099e-08),
    18: (-4.577, -3.304e-02, 5.539e-03, -6.445e-04, 5.038e-05, -2.448e-06, 6.408e-08, -6.651e-10),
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
