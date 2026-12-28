"""US10191248B2/example-4: miniature camera lens, 7 elements, 7.07 mm, f/2.08. RayOptics 0.9.12.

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
EPD = 7.07 / 2.08
HALF_FIELD = 35.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.503, None),  # 1: stop
    (3.073, 1.267, (1.5438, 55.57)),
    (22.871, 0.34, None),
    (-10.326, 0.26, (1.6391, 23.25)),
    (17.895, 0.386, None),  # 5
    (9.119, 0.424, (1.5348, 55.66)),
    (-31.044, 0.175, None),
    (-236.297, 0.545, (1.5348, 55.66)),
    (35.694, 0.883, None),
    (-9.388, 0.688, (1.5438, 55.57)),  # 10
    (-2.967, 0.03, None),
    (-20.276, 1.15, (1.6142, 25.58)),
    (-264.821, 0.836, None),
    (-119.618, 0.651, (1.5348, 55.66)),
    (3.022, 0.34, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.631, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 2.812e-04, -1.297e-05, 1.45e-04, -5.933e-05, 0.0, 0.0, 0.0),
    3: (0.0, 4.073e-03, -5.89e-04, -5.893e-04, -4.393e-05, 0.0, 0.0, 0.0),
    4: (0.0, 3.229e-02, -1.288e-02, 2.54e-03, -3.411e-04, 0.0, 0.0, 0.0),
    5: (0.0, 2.923e-02, -1.199e-02, 3.062e-03, -2.729e-04, 0.0, 0.0, 0.0),
    6: (0.0, -8.377e-03, -3.358e-03, 2.511e-04, 5.484e-05, 0.0, 0.0, 0.0),
    7: (0.0, -2.6e-03, -2.397e-03, 1.666e-04, 9.113e-05, 0.0, 0.0, 0.0),
    8: (0.0, -8.781e-03, -1.457e-04, 7.783e-05, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.142e-02, -3.945e-04, -1.944e-04, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -5.936e-03, 3.391e-03, -9.977e-04, 6.473e-05, 0.0, 0.0, 0.0),
    11: (-2.471, 1.218e-03, 1.616e-03, -6.517e-04, 5.661e-05, 0.0, 0.0, 0.0),
    12: (0.0, 4.643e-03, -6.9e-04, -9.624e-04, 3.045e-04, -4.164e-05, 2.097e-06, 0.0),
    13: (0.0, 4.069e-03, -4.052e-03, 8.739e-04, -1.136e-04, 8.695e-06, -3.76e-07, 7.528e-09),
    14: (0.0, -2.814e-02, 8.469e-04, 3.958e-04, -5.176e-05, 2.678e-06, -5.547e-08, 1.932e-10),
    15: (-6.051, -1.968e-02, 2.597e-03, -2.406e-04, 1.426e-05, -4.678e-07, 6.364e-09, 0.0),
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
