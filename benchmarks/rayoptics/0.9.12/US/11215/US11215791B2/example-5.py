"""US11215791B2/example-5: wide-angle lens, 6 elements, 2.75 mm, f/2. RayOptics 0.9.12.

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
EPD = 2.75 / 2
HALF_FIELD = 58.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.3532, (1.535, 55.66)),  # 1
    (17.6434, 0.5695, None),
    (0.0, 0.02, None),  # 3: stop
    (3.65, 0.28, (1.535, 55.66)),
    (3.75, 0.1566, None),  # 5
    (10.0463, 0.6994, (1.535, 55.66)),
    (-1.8672, 0.02, None),
    (2.528, 0.3669, (1.661, 20.37)),
    (1.7648, 0.45, None),
    (-2.9692, 1.0196, (1.535, 55.66)),  # 10
    (-0.8824, 0.02, None),
    (1.8773, 0.5362, (1.661, 20.37)),
    (0.7086, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.3961, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 5.75091e-02, -2.205349e-02, 4.889531e-03, 3.925937e-04, -1.601449e-03, 3.137061e-04, 0.0, 0.0, 0.0),
    2: (0.0, 8.675328e-02, -8.523833e-03, -8.481727e-02, 1.530615e-01, -1.393531e-01, 5.719038e-02, -8.566949e-03, 0.0, 0.0),
    4: (0.0, -4.236754e-03, -1.670084e-01, 7.816639e-01, -2.893526e+00, 5.003854e+00, -3.43957e+00, 0.0, 0.0, 0.0),
    5: (0.0, -5.484052e-03, -9.69182e-02, -1.050343e-02, 5.578023e-01, -1.288654e+00, 1.267613e+00, -5.11815e-01, 0.0, 0.0),
    6: (0.0, -1.683496e-02, -8.487872e-02, 5.206468e-03, 1.730801e-01, -1.34919e-01, 2.674478e-02, 0.0, 0.0, 0.0),
    7: (-0.04802235, -4.039664e-02, -2.312319e-02, 5.024539e-02, -1.12715e-01, 8.830964e-02, 6.207904e-02, -1.244541e-01, 4.818634e-02, 0.0),
    8: (0.0, -1.076991e-01, -2.867322e-02, 6.398217e-02, -3.381646e-02, 2.527314e-02, -3.055435e-02, 1.736126e-02, -3.662398e-03, 0.0),
    9: (0.0, -8.901537e-02, -6.456981e-02, 8.803468e-02, -4.141847e-02, 1.76108e-03, 5.575154e-03, -2.14416e-03, 2.497878e-04, 0.0),
    10: (0.0, 1.248261e-01, -9.576351e-02, 6.307939e-02, -1.947489e-02, 4.041332e-03, -1.118956e-03, 1.716538e-04, -2.171556e-06, 0.0),
    11: (-3.774252, -2.174713e-02, -6.447918e-02, 1.203661e-01, -1.125381e-01, 6.572937e-02, -2.213915e-02, 4.010347e-03, -3.396305e-04, 8.238605e-06),
    12: (-0.4181255, -1.656539e-01, 4.573293e-02, -2.091244e-02, 9.343818e-03, -2.969995e-03, 5.668209e-04, -6.229768e-05, 5.172195e-06, -4.307589e-07),
    13: (-4.195586, -3.19651e-02, -9.224416e-03, 1.171656e-02, -5.507608e-03, 1.554839e-03, -2.815807e-04, 3.193989e-05, -2.063151e-06, 5.776893e-08),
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
