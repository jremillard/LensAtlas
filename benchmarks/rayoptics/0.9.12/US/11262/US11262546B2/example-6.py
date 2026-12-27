"""US11262546B2/example-6: miniature camera lens, 7 elements, 4.33 mm, f/1.72. RayOptics 0.9.12.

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
EPD = 4.33 / 1.72
HALF_FIELD = 38.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.35, None),  # 1: stop
    (1.9994, 0.6386, (1.544, 55.57)),
    (99.6854, 0.03, None),
    (4.4748, 0.2798, (1.671, 19.24)),
    (2.4411, 0.3168, None),  # 5
    (0.0, 0.1404, None),
    (12.8771, 0.4915, (1.544, 55.57)),
    (-4.271, 0.0388, None),
    (-4.5299, 0.2396, (1.661, 20.37)),
    (-105.5176, 0.3506, None),  # 10
    (6.3858, 0.3292, (1.661, 20.37)),
    (2.1307, 0.13, None),
    (2.3939, 0.5182, (1.635, 23.97)),
    (-2.785, 0.3633, None),
    (-8.6909, 0.398, (1.607, 26.65)),  # 15
    (1.8311, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.4365, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.258688, 1.133262e-02, -1.35219e-03, 1.859791e-03, -7.437041e-03, 4.699592e-03, -1.610147e-03, 0.0),
    3: (0.0, 1.136577e-02, 2.40158e-02, -6.58104e-02, 6.371184e-02, -3.36571e-02, 6.862857e-03, 0.0),
    4: (10.99635, -8.577746e-03, 2.63693e-02, -3.49414e-02, 3.225428e-02, -1.874409e-02, 4.037543e-03, 0.0),
    5: (-11.90077, 8.432139e-02, -2.217163e-02, -3.180488e-02, 1.281564e-01, -1.310129e-01, 4.99697e-02, 0.0),
    7: (-0.8447967, -3.037476e-02, -1.860488e-02, 4.026978e-02, -8.70893e-02, 5.364629e-02, -9.342678e-03, 0.0),
    8: (10.22945, 1.785407e-01, -5.221634e-01, 8.129366e-01, -8.688952e-01, 4.970262e-01, -1.100116e-01, 0.0),
    9: (-2.284209, 1.722502e-01, -5.371664e-01, 8.678297e-01, -9.515689e-01, 5.877186e-01, -1.668497e-01, 1.440897e-02),
    10: (0.0, -1.694751e-02, -8.844498e-04, -5.922784e-02, 9.842189e-02, -7.384879e-02, 2.363022e-02, -2.071248e-03),
    11: (9.200564, -2.788119e-01, 3.073536e-01, -2.302913e-01, 2.153227e-02, 8.344914e-02, -5.02332e-02, 8.725941e-03),
    12: (-2.146445, -4.554091e-01, 4.457305e-01, -4.170009e-01, 2.503549e-01, -8.25478e-02, 1.394718e-02, -9.584168e-04),
    13: (0.3025211, -1.458933e-01, 1.345272e-01, -1.384366e-01, 5.429232e-02, -9.056753e-03, 5.829515e-04, -8.878599e-06),
    14: (-19.45961, 2.051076e-02, 1.159395e-01, -1.384435e-01, 6.246566e-02, -1.414817e-02, 1.606194e-03, -7.254667e-05),
    15: (-3.391248, -2.519186e-01, 1.398151e-01, -3.20856e-02, 1.707533e-03, 6.030816e-04, -1.10082e-04, 5.535158e-06),
    16: (-9.150122, -1.759306e-01, 1.176896e-01, -5.16115e-02, 1.380795e-02, -2.165965e-03, 1.808161e-04, -6.154864e-06),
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
