"""US9354427B2/example-6: miniature camera lens, 6 elements, 3.06 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.06 / 2.2
HALF_FIELD = 37.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.155, None),  # 1: stop
    (1.3625, 0.452, (1.544, 55.57)),
    (-14.0759, 0.048, None),
    (50.5761, 0.19, (1.635, 23.91)),
    (2.383, 0.232, None),  # 5
    (3.6079, 0.268, (1.535, 56.16)),
    (3.4, 0.333, None),
    (-2.6281, 0.488, (1.544, 55.57)),
    (-0.6567, 0.069, None),
    (2.423, 0.223, (1.535, 56.16)),  # 10
    (0.736, 0.383, None),
    (-2.5616, 0.195, (1.535, 56.16)),
    (-80.3679, 0.1, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.542, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.5529, -4.475e-02, 2.53e-02, -5.731e-01, 7.221e-01, 9.255e-01, -2.96e+00),
    3: (0.0, -3.264e-01, 2.073e+00, -7.936e+00, 1.776e+01, -2.56e+01, 1.558e+01),
    4: (0.0, -5.312e-01, 3.695e+00, -1.211e+01, 2.411e+01, -3.265e+01, 2.091e+01),
    5: (-26.44, -1.288e-01, 1.594e+00, -3.988e+00, 5.913e+00, -6.945e+00, 4.41e+00),
    6: (0.0, -4.876e-01, 4.384e-01, -4.459e-01, 1.118e+00, -8.321e-01, 0.0),
    7: (0.0, -2.565e-01, 1.183e-01, -2.816e-01, 4.144e-01, 0.0, 0.0),
    8: (0.0, 1.65e-01, -6.893e-02, -4.22e-03, -8.912e-02, 5.659e-02, 0.0),
    9: (-4.677, -2.263e-01, 3.482e-01, -1.691e-01, 9.138e-02, -6.628e-02, 1.613e-02),
    10: (0.0, -3.285e-01, 7.124e-02, 1.991e-02, -1.178e-02, 3.772e-03, -1.021e-03),
    11: (-8.073, -2.039e-01, 9.629e-02, -4.098e-02, 1.397e-02, -3.311e-03, 3.329e-04),
    12: (0.0, 5.874e-02, -8.311e-03, 1.666e-04, 1.675e-04, 0.0, 0.0),
    13: (0.0, -3.244e-02, 6.388e-03, -1.115e-03, 7.448e-05, 0.0, 0.0),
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
