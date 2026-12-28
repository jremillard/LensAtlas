"""US9229195B2/example-2: miniature camera lens, 5 elements, 2.86 mm, f/2.42. RayOptics 0.9.12.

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
EPD = 2.86 / 2.42
HALF_FIELD = 44.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.021, None),  # 1: stop
    (5.417, 0.742, (1.544, 55.57)),
    (-1.269, 0.025, None),
    (7.599, 0.28, (1.635, 23.91)),
    (1.661, 0.558, None),  # 5
    (-1.484, 0.644, (1.544, 55.57)),
    (-0.865, 0.025, None),
    (3.261, 0.315, (1.535, 56.16)),
    (4.254, 0.062, None),
    (7.279, 0.41, (1.535, 56.16)),  # 10
    (1.2087, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.683, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -6.441e-02, -6.054e-01, 1.635e+00, -2.117e+00, 0.0, 0.0, 0.0),
    3: (-10.9, -4.927e-01, 7.384e-01, -1.369e+00, 1.826e+00, -1.176e+00, 0.0, 0.0),
    4: (0.0, -1.1e-01, -5.458e-02, 3.684e-01, -2.901e-01, 4.037e-02, 0.0, 0.0),
    5: (-9.511, 3.777e-03, 5.149e-02, -1.095e-01, 1.176e-01, -4.986e-02, -6.136e-03, 0.0),
    6: (0.2626, 1.06e-01, -1.048e-01, 4.312e-01, -1.929e-01, -2.099e-01, 2.244e-01, -6.216e-02),
    7: (-4.52, -5.86e-01, 9.733e-01, -1.273e+00, 1.186e+00, -5.592e-01, 1.028e-01, 0.0),
    8: (-3.711, -2.448e-01, 1.326e-01, -3.061e-02, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.228e-01, 4.712e-02, -7.851e-03, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -4.596e-02, 3.492e-03, 9.269e-06, 0.0, 0.0, 0.0, 0.0),
    11: (-4.851, -1.185e-01, 7.877e-02, -4.543e-02, 1.781e-02, -4.399e-03, 5.91e-04, -3.239e-05),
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
