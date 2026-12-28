"""US12313907B2/example-2: miniature camera lens, 6 elements, 5.89 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 5.89 / 2.4
HALF_FIELD = 26.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.6441, None),  # 1: stop
    (1.4826, 0.906, (1.544, 55.86)),
    (8.2502, 0.0975, None),
    (5.0511, 0.24, (1.671, 19.48)),
    (2.2029, 0.3625, None),  # 5
    (7.5813, 0.27, (1.535, 55.66)),
    (4.7183, 0.4571, None),
    (4.6647, 0.2439, (1.671, 19.48)),
    (5.5819, 0.9989, None),
    (-14.4325, 0.335, (1.544, 55.86)),  # 10
    (4.4764, 0.09, None),
    (0.0, 0.5792, (1.671, 19.48)),
    (-13.4677, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.4062, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.11072e-03, -2.216007e-03, 8.43512e-03, -7.032401e-03, 2.819075e-03, 0.0, 0.0),
    3: (0.0, -1.001271e-01, 2.631724e-01, -2.421637e-01, 1.137997e-01, -2.398434e-02, 0.0, 0.0),
    4: (0.0, -3.039921e-01, 8.367468e-01, -1.18276e+00, 1.222957e+00, -9.112932e-01, 4.170472e-01, -8.567484e-02),
    5: (0.0, -2.949919e-01, 9.040029e-01, -1.299532e+00, 1.14836e+00, 3.991679e-01, -1.725056e+00, 1.091362e+00),
    6: (0.0, -2.304971e-01, 1.974684e-01, 1.112546e+00, -3.415441e+00, 4.972776e+00, -3.81128e+00, 1.230987e+00),
    7: (0.0, -2.258548e-01, 5.032405e-01, -3.833125e-01, 3.827207e-01, -4.116873e-01, 1.908181e-01, 0.0),
    8: (0.0, -2.545218e-01, 2.604819e-01, -3.137354e-01, 4.2344e-01, -3.358249e-01, 1.222738e-01, -1.591767e-02),
    9: (0.0, -2.114849e-01, 2.161776e-01, -2.700568e-01, 3.353596e-01, -2.406263e-01, 8.416752e-02, -1.144347e-02),
    10: (0.0, -1.542949e-01, 5.143679e-02, -2.766835e-02, 2.132583e-02, -7.772461e-03, 1.309079e-03, -8.516965e-05),
    11: (0.0, -1.51232e-01, 5.5138e-02, -1.873784e-02, 4.660879e-03, -7.175402e-04, 5.311128e-05, 0.0),
    12: (0.0, -6.461189e-02, 3.433126e-02, -1.308644e-02, 2.484394e-03, -1.172697e-04, -1.695146e-05, 1.359126e-06),
    13: (0.0, -5.967387e-02, 3.188756e-02, -1.344467e-02, 3.833021e-03, -7.36714e-04, 8.789036e-05, -4.628244e-06),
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
