"""US11573399B2/table-9: miniature camera lens, 3 elements, 1.825 mm, f/2.42. RayOptics 0.9.12.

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
EPD = 1.825 / 2.42
HALF_FIELD = 43.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.408, None),  # 1: stop
    (1.648, 0.421, (1.5444, 55.82)),
    (-4.014, 0.379, None),
    (-0.558, 0.219, (1.5444, 55.82)),
    (-1.228, 0.189, None),  # 5
    (0.422, 0.368, (1.5444, 55.82)),
    (0.54, 0.945, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-25.284, 8.814e-01, -1.3388e+01, 1.3413e+02, -8.4444e+02, 3.0459e+03, -5.8814e+03, 4.7126e+03, 0.0, 0.0),
    3: (16.513, 1.4779e+00, -7.7263e+01, 1.6155e+03, -1.9742e+04, 1.4055e+05, -5.4006e+05, 8.6623e+05, 0.0, 0.0),
    4: (-1.0829, -1.0528e+00, -5.8863e+01, 1.4904e+03, -1.8875e+04, 1.3036e+05, -4.7758e+05, 8.5826e+05, -5.7532e+05, 0.0),
    5: (-7.2999, -9.88e+00, 1.1397e+02, -1.1256e+03, 7.9215e+03, -3.795e+04, 1.1655e+05, -2.001e+05, 1.4323e+05, 0.0),
    6: (-6.2209, -4.0409e-01, -1.3323e+00, 8.0393e+00, -1.8999e+01, 2.5984e+01, -2.1873e+01, 1.1145e+01, -3.1483e+00, 3.7809e-01),
    7: (-4.149, -7.7526e-01, 1.6103e+00, -3.1228e+00, 4.957e+00, -5.7506e+00, 4.4704e+00, -2.1648e+00, 5.8458e-01, -6.6815e-02),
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
