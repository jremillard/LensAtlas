"""US12831098B2/table-1: miniature camera lens, 5 elements, 2.806 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 2.806 / 2.04
HALF_FIELD = 44.875

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.054, None),  # 1: stop
    (2.842, 0.771, (1.5444, 55.82)),
    (-1.735, 0.04, None),
    (-5.751, 0.227, (1.67, 19.39)),
    (3.681, 0.198, None),  # 5
    (91.473, 0.339, (1.5444, 55.82)),
    (-60.657, 0.217, None),
    (-1.185, 0.435, (1.5444, 55.82)),
    (-1.403, 0.04, None),
    (1.017, 0.885, (1.5346, 55.69)),  # 10
    (0.987, 0.7, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.35, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-12.062, 6.7177e-03, 1.876e-01, -3.4213e+00, 2.8472e+01, -1.4977e+02, 4.8799e+02, -9.5328e+02, 1.0202e+03, -4.5951e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-6.6134, 9.4544e-01, -9.264e+00, 5.4749e+01, -2.4404e+02, 7.9758e+02, -1.831e+03, 2.7637e+03, -2.4399e+03, 9.4803e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-16.588, 1.1948e+00, -1.0849e+01, 6.9255e+01, -3.5772e+02, 1.4119e+03, -4.051e+03, 8.023e+03, -1.0279e+04, 7.6232e+03, -2.4807e+03, 0.0, 0.0, 0.0, 0.0),
    5: (-36.479, 4.0148e-01, -3.0641e+00, 1.4988e+01, -6.0772e+01, 1.8502e+02, -3.9521e+02, 5.4524e+02, -4.257e+02, 1.4074e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (970.1, 7.1071e-02, -3.102e+00, 2.6716e+01, -2.3813e+02, 1.7243e+03, -9.1713e+03, 3.5052e+04, -9.5993e+04, 1.8779e+05, -2.5942e+05, 2.4665e+05, -1.5342e+05, 5.6202e+04, -9.1996e+03),
    7: (92.997, 4.7062e-01, -4.1155e+00, 2.858e+01, -1.901e+02, 9.6783e+02, -3.5761e+03, 9.5605e+03, -1.8608e+04, 2.64e+04, -2.7032e+04, 1.9467e+04, -9.3593e+03, 2.698e+03, -3.5271e+02),
    8: (-2.6484, 1.2311e+00, -6.4097e+00, 3.7812e+01, -1.9736e+02, 7.6539e+02, -2.1285e+03, 4.2443e+03, -6.0843e+03, 6.2056e+03, -4.3348e+03, 1.8824e+03, -3.7237e+02, -3.4874e+01, 2.2097e+01),
    9: (-0.98606, -1.3766e+00, 1.3244e+01, -9.0984e+01, 4.4951e+02, -1.596e+03, 4.1011e+03, -7.6737e+03, 1.0483e+04, -1.0421e+04, 7.4441e+03, -3.7188e+03, 1.2325e+03, -2.4335e+02, 2.1651e+01),
    10: (-25.987, 3.1564e-01, -2.6077e+00, 9.611e+00, -2.5156e+01, 4.8055e+01, -6.7037e+01, 6.831e+01, -5.0822e+01, 2.7472e+01, -1.0647e+01, 2.8779e+00, -5.1472e-01, 5.4711e-02, -2.6157e-03),
    11: (-5.0028, -2.063e-02, -2.2484e-01, 5.4265e-01, -7.6496e-01, 7.3753e-01, -5.0756e-01, 2.5339e-01, -9.2282e-02, 2.445e-02, -4.6534e-03, 6.1902e-04, -5.4587e-05, 2.8651e-06, -6.7711e-08),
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
