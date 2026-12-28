"""US12831098B2/table-5: miniature camera lens, 5 elements, 3.697 mm, f/2.69. RayOptics 0.9.12.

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
EPD = 3.697 / 2.69
HALF_FIELD = 36.975

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.024, None),  # 1: stop
    (4.032, 0.935, (1.5444, 55.82)),
    (-1.512, 0.043, None),
    (-7.07, 0.288, (1.67, 19.39)),
    (3.646, 0.202, None),  # 5
    (271.561, 0.434, (1.5444, 55.82)),
    (-225.557, 0.267, None),
    (-1.148, 0.391, (1.5444, 55.82)),
    (-1.618, 0.068, None),
    (1.059, 0.759, (1.5346, 55.69)),  # 10
    (1.073, 0.9, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.661, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-20.868, -1.6526e-02, 1.6883e-01, -3.3932e+00, 2.8585e+01, -1.4958e+02, 4.8764e+02, -9.5336e+02, 1.0165e+03, -4.529e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-6.9492, 9.5198e-01, -9.2593e+00, 5.4781e+01, -2.4397e+02, 7.9768e+02, -1.8313e+03, 2.7634e+03, -2.4401e+03, 9.495e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-58.061, 1.2581e+00, -1.0822e+01, 6.9354e+01, -3.5785e+02, 1.4119e+03, -4.0509e+03, 8.023e+03, -1.0279e+04, 7.624e+03, -2.4811e+03, 0.0, 0.0, 0.0, 0.0),
    5: (-38.887, 4.1964e-01, -3.0484e+00, 1.4988e+01, -6.0781e+01, 1.8505e+02, -3.9517e+02, 5.4534e+02, -4.2565e+02, 1.4068e+02, -2.3088e-01, 0.0, 0.0, 0.0, 0.0),
    6: (88422.0, 9.1118e-02, -3.0839e+00, 2.6655e+01, -2.3808e+02, 1.7243e+03, -9.1714e+03, 3.5052e+04, -9.5993e+04, 1.8779e+05, -2.5942e+05, 2.4665e+05, -1.5342e+05, 5.6202e+04, -9.2001e+03),
    7: (50747.0, 4.5172e-01, -4.1175e+00, 2.8605e+01, -1.9012e+02, 9.6782e+02, -3.5761e+03, 9.5605e+03, -1.8608e+04, 2.64e+04, -2.7032e+04, 1.9467e+04, -9.3592e+03, 2.698e+03, -3.527e+02),
    8: (-2.0957, 1.2489e+00, -6.4023e+00, 3.777e+01, -1.9736e+02, 7.6541e+02, -2.1285e+03, 4.2443e+03, -6.0843e+03, 6.2056e+03, -4.3348e+03, 1.8824e+03, -3.7236e+02, -3.4874e+01, 2.2077e+01),
    9: (-2.2789, -1.3688e+00, 1.322e+01, -9.0972e+01, 4.4951e+02, -1.596e+03, 4.1011e+03, -7.6737e+03, 1.0483e+04, -1.0421e+04, 7.4441e+03, -3.7188e+03, 1.2325e+03, -2.4335e+02, 2.1651e+01),
    10: (-26.346, 2.3294e-01, -2.5619e+00, 9.5936e+00, -2.5156e+01, 4.8058e+01, -6.7037e+01, 6.831e+01, -5.0822e+01, 2.7472e+01, -1.0647e+01, 2.8779e+00, -5.1469e-01, 5.4718e-02, -2.6318e-03),
    11: (-6.0258, -3.6572e-02, -2.2223e-01, 5.4321e-01, -7.653e-01, 7.3758e-01, -5.0756e-01, 2.5339e-01, -9.2282e-02, 2.445e-02, -4.6534e-03, 6.1903e-04, -5.4586e-05, 2.8651e-06, -6.7866e-08),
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
