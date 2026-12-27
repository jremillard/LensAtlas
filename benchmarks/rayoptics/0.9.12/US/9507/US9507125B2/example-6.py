"""US9507125B2/example-6: miniature camera lens, 7 elements, 7.47 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 7.47 / 2.4
HALF_FIELD = 38.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.228, 0.485, (1.5438, 55.57)),  # 1
    (21.299, 0.185, None),
    (0.0, 0.071, None),  # 3: stop
    (-17.571, 0.527, (1.5438, 55.57)),
    (-6.745, 0.018, None),  # 5
    (4.767, 0.453, (1.6349, 23.97)),
    (2.643, 0.312, None),
    (9.287, 0.552, (1.5438, 55.57)),
    (-11.453, 1.01, None),
    (-2.332, 1.363, (1.5438, 55.57)),  # 10
    (-2.306, 0.02, None),
    (6.453, 1.5, (1.5438, 55.57)),
    (4.512, 1.21, None),
    (-6.0891, 0.774, (1.6142, 25.58)),
    (-95.0, 0.3, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.684, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -7.587e-03, -2.348e-03, -1.446e-04, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -8.307e-03, 1.567e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 9.881e-03, 1.348e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 5.442e-03, -1.394e-03, -1.481e-03, 3.659e-04, 0.0, 0.0, 0.0),
    6: (-29.7, -1.009e-02, -3.885e-04, -1.77e-05, 1.067e-04, 0.0, 0.0, 0.0),
    7: (-7.426, -4.272e-03, 1.278e-03, 2.871e-04, -1.215e-04, 2.015e-05, -7.263e-07, 0.0),
    8: (0.0, -1.655e-03, 1.102e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 4.557e-03, 1.515e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 1.858e-02, -1.713e-03, 3.873e-04, 0.0, 0.0, 0.0, 0.0),
    11: (-0.8168, -2.357e-03, 5.729e-04, -1.264e-04, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -1.879e-02, 8.013e-04, -8.057e-05, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -1.394e-02, 5.864e-04, -2.756e-05, 2.617e-07, 0.0, 0.0, 0.0),
    14: (0.0, -4.41e-05, 4.363e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -5.882e-03, 2.12e-04, -1.138e-06, -2.542e-08, -5.281e-10, 2.265e-11, -1.851e-12),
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
