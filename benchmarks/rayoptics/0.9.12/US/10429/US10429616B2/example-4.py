"""US10429616B2/example-4: miniature camera lens, 5 elements, 3.92 mm, f/2.08. RayOptics 0.9.12.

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
EPD = 3.92 / 2.08
HALF_FIELD = 39.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.30501, None),  # 1: stop
    (1.468, 0.55834, (1.544, 55.86)),
    (3.93602, 0.10029, None),
    (3.0506, 0.24, (1.65, 21.54)),
    (2.0, 0.261, None),  # 5
    (5.80615, 0.48839, (1.535, 55.66)),
    (-200.0, 0.45017, None),
    (-3.6002, 0.5913, (1.535, 55.66)),
    (-0.97127, 0.05, None),
    (-3.96086, 0.755, (1.535, 55.66)),  # 10
    (1.30408, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.44436, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 3.340983e-03, -9.074487e-04, 1.934225e-02, -3.491802e-03, 0.0, 0.0, 0.0),
    3: (0.0, -1.541695e-01, 2.298893e-01, -8.550991e-02, -4.518595e-02, 0.0, 0.0, 0.0),
    4: (0.0, -3.193269e-01, 5.19582e-01, -3.211624e-01, 9.594125e-05, 0.0, 0.0, 0.0),
    5: (0.0, -2.270911e-01, 4.368899e-01, -2.714883e-01, 7.685172e-02, 0.0, 0.0, 0.0),
    6: (0.0, -1.233168e-01, 1.478043e-02, 1.40047e-02, 1.610789e-02, 1.498791e-02, 0.0, 0.0),
    7: (0.0, -5.874683e-02, -5.717421e-02, 4.524631e-02, -5.570491e-02, 3.858503e-02, 0.0, 0.0),
    8: (0.0, 5.186728e-02, -1.079081e-01, 1.419318e-01, -1.812094e-01, 1.355319e-01, -5.953312e-02, 1.157691e-02),
    9: (-2.399836, 9.629135e-02, -1.906765e-01, 2.144282e-01, -1.097595e-01, 2.694781e-02, -2.843158e-03, 6.311781e-05),
    10: (0.0, -9.538889e-02, 1.149096e-02, 2.921532e-02, -1.343619e-02, 2.272898e-03, -1.297585e-04, -1.446658e-06),
    11: (-9.29336, -8.925838e-02, 4.363381e-02, -1.72535e-02, 4.387023e-03, -6.917903e-04, 5.944739e-05, -2.060227e-06),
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
