"""US11988815B2/example-3: wide-angle lens, 5 elements, 3.02 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.02 / 2
HALF_FIELD = 47.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.067, None),  # 1: stop
    (2.2326, 0.4369, (1.535, 55.69)),
    (19.828, 0.3019, None),
    (-104.5833, 0.5001, (1.535, 55.69)),
    (-4.001, 0.1877, None),  # 5
    (-1.8842, 0.2954, (1.671, 19.24)),
    (-6.7131, 0.1087, None),
    (17.6295, 0.5508, (1.544, 55.93)),
    (-1.9414, 0.0504, None),
    (0.0, 0.4147, (1.671, 19.24)),  # 10
    (0.0, 0.1432, None),
    (1.1601, 0.4669, (1.614, 25.59)),
    (0.7564, 0.5205, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.4215, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (2.409809, -7.990881e-02, 4.24743e-01, -5.586842e+00, 3.242759e+01, -1.076542e+02, 2.054653e+02, -2.125888e+02, 9.638189e+01, -5.763826e+00),
    3: (0.0, -9.984401e-02, 9.749903e-02, -2.226728e+00, 1.435999e+01, -5.337334e+01, 1.168286e+02, -1.499198e+02, 1.04534e+02, -3.063189e+01),
    4: (0.0, -1.802391e-01, 1.041163e+00, -6.48712e+00, 2.121656e+01, -4.141637e+01, 4.740881e+01, -3.03833e+01, 1.015691e+01, -1.661073e+00),
    5: (0.0, -4.166665e-02, -1.096449e+00, 7.845364e+00, -3.064816e+01, 7.071787e+01, -1.006184e+02, 8.644932e+01, -4.086994e+01, 8.11132e+00),
    6: (0.0, -1.786831e-01, -1.190949e+00, 8.544124e+00, -2.843405e+01, 5.750765e+01, -7.368867e+01, 5.863114e+01, -2.633258e+01, 5.069972e+00),
    7: (0.0, 1.7933e-02, -1.013549e+00, 3.315976e+00, -6.966198e+00, 9.759149e+00, -8.7391e+00, 4.798684e+00, -1.471428e+00, 1.928688e-01),
    8: (0.0, 3.473222e-01, -4.519835e-01, 2.982092e-01, -1.447026e-01, 6.498085e-02, -2.746585e-02, 8.57527e-03, -1.564834e-03, 1.215338e-04),
    9: (0.0, 5.301315e-01, -3.222871e-01, 3.687885e-02, 2.583585e-02, 1.487424e-02, -2.413957e-02, 1.035813e-02, -1.986269e-03, 1.472137e-04),
    10: (-1.08695, 6.472134e-01, -1.078086e+00, 1.088444e+00, -7.688489e-01, 3.67634e-01, -1.138228e-01, 2.15704e-02, -2.259241e-03, 9.991561e-05),
    11: (0.0, 5.015346e-01, -7.089166e-01, 5.782329e-01, -3.28549e-01, 1.286336e-01, -3.330541e-02, 5.374759e-03, -4.857496e-04, 1.868914e-05),
    12: (-1.943378, -1.71042e-01, -1.524443e-02, 8.846323e-02, -7.529794e-02, 3.264548e-02, -7.98284e-03, 1.116295e-03, -8.359962e-05, 2.607909e-06),
    13: (-3.065216, -1.34663e-01, 6.907869e-02, -2.91969e-02, 9.118857e-03, -2.041988e-03, 3.165572e-04, -3.156952e-05, 1.788559e-06, -4.33044e-08),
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
