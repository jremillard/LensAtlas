"""US9638837B2/example-7: miniature camera lens, 5 elements, 2.91 mm, f/2.42. RayOptics 0.9.12.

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
EPD = 2.91 / 2.42
HALF_FIELD = 37.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (1.131, 0.4, (1.544, 55.57)),
    (-7.72, 0.024, None),
    (10.365, 0.182, (1.635, 23.97)),
    (1.592, 0.235, None),  # 5
    (60.869, 0.275, (1.544, 55.57)),
    (-7.456, 0.3, None),
    (-2.576, 0.331, (1.544, 55.57)),
    (-3.018, 0.201, None),
    (1.336, 0.567, (1.535, 56.16)),  # 10
    (1.008, 0.22, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.486, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.94, 1.49e-01, -1.08e-01, 5.608e-01, -1.782e+00, 8.073e-01, 0.0, 0.0),
    3: (0.0, 3.444e-01, -8.438e-01, -1.182e-01, 1.339e+00, -1.398e+00, 0.0, 0.0),
    4: (-30.15, 3.008e-01, -3.406e-01, -9.407e-01, 1.467e+00, 1.359e+00, -9.59e-01, 0.0),
    5: (0.0, 1.254e-02, 5.621e-01, -1.032e+00, 9.258e-01, 6.297e-01, 5.729e-01, 0.0),
    6: (0.0, -2.189e-01, 2.45e-01, 1.611e-01, 8.196e-01, -1.308e+00, 1.48e+00, 0.0),
    7: (63.62, -2.013e-01, 1.032e-01, 1.849e-01, -4.426e-01, 6.357e-01, 9.809e-01, 0.0),
    8: (-3.199, 1.979e-01, -7.684e-01, 5.594e-01, -3.687e-01, -1.494e-01, 2.43e-01, -9.787e-01),
    9: (1.959, 7.999e-03, 9.977e-02, -1.902e-01, 2.998e-02, 1.715e-02, 1.084e-02, -2.096e-02),
    10: (-9.981, -2.422e-01, 1.11e-01, -9.081e-03, -6.33e-03, -2.438e-03, 2.556e-04, 3.498e-04),
    11: (-4.785, -1.629e-01, 8.434e-02, -3.193e-02, 5.759e-03, -7.46e-05, -1.286e-04, 8.32e-06),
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
