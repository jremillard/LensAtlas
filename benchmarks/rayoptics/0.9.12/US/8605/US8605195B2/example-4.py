"""US8605195B2/example-4: miniature camera lens, 4 elements, 5.086 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 5.086 / 2.8
HALF_FIELD = 34.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.672, 0.747, (1.5447, 56.2)),  # 1
    (-8.303, -0.039, None),
    (0.0, 0.139, None),  # 3: stop
    (-6.343, 0.401, (1.632, 23.4)),
    (6.928, 0.735, None),  # 5
    (-2.575, 1.53, (1.5447, 56.2)),
    (-1.289, 0.358, None),
    (-3.218, 0.5, (1.5447, 56.2)),
    (2.763, 0.685, None),
    (0.0, 0.145, (1.5163, 64.1)),  # 10
    (0.0, 0.514286, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.43621, 5.2489e-03, -2.672e-02, 2.8548e-02, -3.0336e-02, 0.0, 0.0),
    2: (-50.0, 2.4124e-02, -3.7816e-02, -2.3718e-02, 1.2532e-02, 0.0, 0.0),
    4: (-50.0, 1.132e-01, -4.5423e-02, -2.445e-02, 6.1165e-02, -1.7268e-02, 0.0),
    5: (-25.694, 1.3699e-01, -1.8304e-02, 1.1632e-02, 1.2867e-02, 2.391e-02, 0.0),
    6: (1.6704, -3.9931e-02, -5.3281e-02, 5.6912e-02, -5.3272e-02, 1.0669e-02, 0.0),
    7: (-3.9432, -1.113e-01, 5.8456e-02, -2.9063e-02, 9.4954e-03, -1.1296e-03, 0.0),
    8: (-1.4244, -6.3293e-02, 2.1853e-02, -8.0112e-04, -4.6267e-04, 6.872e-05, -2.9564e-06),
    9: (-22.197, -5.4411e-02, 1.3155e-02, -2.3016e-03, 2.2512e-04, -1.0325e-05, 1.8137e-07),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
