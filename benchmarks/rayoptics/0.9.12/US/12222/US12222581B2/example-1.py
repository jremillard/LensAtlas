"""US12222581B2/example-1: miniature camera lens, 5 elements, 3.7 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.7 / 2
HALF_FIELD = 39.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.3588, None),  # 1: stop
    (1.2203, 0.6097, (1.535, 55.69)),
    (5.5663, 0.0537, None),
    (12.166, 0.2, (1.661, 20.37)),
    (3.4733, 0.3097, None),  # 5
    (-28.6625, 0.4, (1.614, 25.59)),
    (-31.3208, 0.4265, None),
    (-7.8507, 0.5146, (1.535, 55.69)),
    (-1.3706, 0.1753, None),
    (-7.1976, 0.5127, (1.535, 55.69)),  # 10
    (1.3952, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.2838, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.6442009, 1.998263e-02, 2.042566e-01, -7.227408e-01, 1.60352e+00, -2.03553e+00, 1.380844e+00, -4.538982e-01, 0.0, 0.0),
    3: (0.0, -6.092753e-02, -1.137059e+00, 6.458684e+00, -1.687084e+01, 2.391524e+01, -1.792066e+01, 5.544517e+00, 0.0, 0.0),
    4: (0.0, -7.647532e-02, -8.891448e-01, 6.960006e+00, -1.995914e+01, 3.045298e+01, -2.425421e+01, 8.047653e+00, 0.0, 0.0),
    5: (8.019344, 8.385006e-03, -3.166782e-01, 4.001527e+00, -1.334958e+01, 2.41779e+01, -2.282176e+01, 9.70217e+00, 0.0, 0.0),
    6: (0.0, -1.777942e-01, -1.649236e-01, 7.290064e-01, -2.078353e+00, 3.428064e+00, -3.268401e+00, 1.371069e+00, 0.0, 0.0),
    7: (0.0, -1.472273e-01, 1.289102e-01, -6.545542e-01, 1.657575e+00, -2.219747e+00, 1.561463e+00, -4.330539e-01, 0.0, 0.0),
    8: (0.0, 7.623529e-02, -3.659808e-01, 6.318437e-01, -8.232734e-01, 7.393829e-01, -4.593076e-01, 1.959055e-01, -5.032627e-02, 5.63546e-03),
    9: (-5.753058, -5.506982e-02, -7.944182e-02, 1.969281e-01, -2.03092e-01, 1.608408e-01, -9.067754e-02, 3.109594e-02, -5.690775e-03, 4.250815e-04),
    10: (1.312877, -3.06855e-01, 1.465386e-01, 5.435976e-02, -7.353972e-02, 3.094931e-02, -7.069209e-03, 9.387802e-04, -6.835416e-05, 2.108956e-06),
    11: (-8.511152, -1.868552e-01, 1.469933e-01, -8.930352e-02, 3.910967e-02, -1.207762e-02, 2.509478e-03, -3.314435e-04, 2.525655e-05, -8.512804e-07),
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
