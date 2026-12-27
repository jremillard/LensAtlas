"""US11573399B2/table-1: miniature camera lens, 3 elements, 1.751 mm, f/2.42. RayOptics 0.9.12.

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
EPD = 1.751 / 2.42
HALF_FIELD = 44.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.34, None),  # 1: stop
    (1.738, 0.326, (1.5444, 55.82)),
    (-6.194, 0.412, None),
    (-0.909, 0.276, (1.5444, 55.82)),
    (-2.567, 0.149, None),  # 5
    (0.464, 0.365, (1.5444, 55.82)),
    (0.672, 0.95, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-22.34, 3.004e-01, -3.1452e+00, 2.1153e+01, -1.4623e+02, 6.4949e+02, -1.6026e+03, 1.6198e+03, 0.0, 0.0),
    3: (14.656, -1.9037e-01, -7.3486e+00, 1.1777e+02, -1.0663e+03, 5.8817e+03, -1.9989e+04, 3.2547e+04, 0.0, 0.0),
    4: (-1.2769, -2.8279e+00, 5.0599e+01, -9.0817e+02, 1.0398e+04, -7.7977e+04, 3.8083e+05, -1.1344e+06, 1.8425e+06, -1.2404e+06),
    5: (-10.094, -7.9762e+00, 9.0252e+01, -8.9293e+02, 6.1822e+03, -2.8427e+04, 8.358e+04, -1.4733e+05, 1.393e+05, -5.3383e+04),
    6: (-6.0898, -1.3695e-01, -3.1551e+00, 1.2645e+01, -2.6083e+01, 3.343e+01, -2.7349e+01, 1.3885e+01, -3.9882e+00, 4.9544e-01),
    7: (-2.0213, -8.5511e-01, 5.0741e-01, 1.2697e+00, -3.7611e+00, 4.7684e+00, -3.5119e+00, 1.5478e+00, -3.7947e-01, 3.9889e-02),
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
