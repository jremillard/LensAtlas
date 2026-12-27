"""US10663695B2/example-2: miniature camera lens, 6 elements, 3.9 mm, f/1.7. RayOptics 0.9.12.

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
EPD = 3.9 / 1.7
HALF_FIELD = 39.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.4019, None),  # 1: stop
    (1.635, 0.7292, (1.544, 55.86)),
    (5.7021, 0.0251, None),
    (5.2817, 0.21, (1.661, 20.37)),
    (4.7295, 0.486, None),  # 5
    (-10.7171, 0.52, (1.661, 20.37)),
    (53.3091, 0.053, None),
    (-5.0641, 0.8208, (1.535, 55.66)),
    (-1.3275, 0.02, None),
    (9.3047, 0.4402, (1.614, 25.58)),  # 10
    (3.1645, 0.2478, None),
    (2.9756, 0.3982, (1.535, 55.66)),
    (1.2591, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.4224, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 2.219251e-02, -1.21277e-01, 3.701759e-01, -6.52127e-01, 6.415483e-01, -3.353906e-01, 6.916489e-02),
    3: (0.0, -2.976772e-01, 5.444987e-01, -6.287588e-01, 4.518719e-01, -2.364737e-01, 8.961423e-02, -1.674795e-02),
    4: (0.0, -3.056814e-01, 6.379732e-01, -8.156447e-01, 8.136551e-01, -6.468779e-01, 3.539939e-01, -8.341943e-02),
    5: (0.0, -3.45255e-02, -6.735155e-03, 3.74574e-01, -8.620695e-01, 9.230198e-01, -4.606896e-01, 7.676398e-02),
    6: (0.0, -1.64932e-01, 3.64591e-01, -1.771822e+00, 4.361607e+00, -6.191618e+00, 4.638928e+00, -1.432825e+00),
    7: (0.0, -2.494229e-01, 5.057084e-01, -6.910521e-01, 4.768979e-01, -1.309076e-01, -1.238421e-02, 1.095139e-02),
    8: (0.0, -2.560977e-01, 8.167351e-01, -1.216382e+00, 1.061007e+00, -5.317915e-01, 1.411584e-01, -1.541334e-02),
    9: (-4.564791, -2.327232e-02, -1.168705e-01, 1.748212e-01, -1.188553e-01, 5.464838e-02, -1.503413e-02, 1.694523e-03),
    10: (-1.0, 1.542401e-01, -3.737136e-01, 3.201396e-01, -1.690332e-01, 5.14454e-02, -8.221265e-03, 5.506661e-04),
    11: (-1.0, 1.201724e-02, -1.418516e-01, 1.044357e-01, -4.287407e-02, 1.059235e-02, -1.446448e-03, 8.330305e-05),
    12: (0.0, -4.057406e-01, 2.332138e-01, -7.129138e-02, 1.310337e-02, -1.464649e-03, 9.236738e-05, -2.548786e-06),
    13: (-6.518657, -1.934956e-01, 1.06344e-01, -3.201358e-02, 5.728403e-03, -6.109739e-04, 3.639795e-05, -9.473625e-07),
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
