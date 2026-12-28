"""US9606330B2/example-1: camera lens, 7 elements, 29.19 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 29.19 / 2.88
HALF_FIELD = 25.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (48.297, 0.8, (1.5927, 35.3)),  # 1
    (7.557, 3.04, (1.91082, 35.3)),
    (122.738, 1.22, None),
    (0.0, 1.8, None),  # 4: stop
    (-15.443, 0.7, (1.5927, 35.3)),  # 5
    (6.416, 5.06, (1.62041, 60.3)),
    (-9.746, 0.6, None),
    (-7.554, 2.8, (1.58313, 59.5)),
    (-22.919, 4.5, None),
    (-12.915, 1.7, (1.84666, 23.8)),  # 10
    (-21.162, 0.2, None),
    (-202.774, 4.3, (1.90366, 31.3)),
    (-22.487, 6.0, None),
    (0.0, 2.8, (1.5168, 64.2)),
    (0.0, 5.173894, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (-1.0, 6.9622149e-03, -1.7251603e-02, 2.2394554e-02, -1.5275629e-02, 3.1350624e-03, 2.6653676e-03, -1.9393093e-03, 2.5998419e-04, 1.7720892e-04, -6.8579204e-05, -9.9188983e-07, 4.5920468e-06, -6.0414099e-07, -1.0345902e-07, 2.8011243e-08, -2.2694472e-10, -4.0009448e-10, 2.8985323e-11),
    9: (-1.0, 6.2340893e-03, -1.074383e-02, 9.6956861e-03, -3.9915108e-03, -1.2002494e-04, 8.1445534e-04, -2.8017286e-04, -3.9636624e-06, 2.3185531e-05, -4.0771733e-06, -5.2082735e-07, 2.3298727e-07, -1.1418578e-08, -4.3437939e-09, 5.8129007e-10, 1.3062657e-11, -6.2155182e-12, 3.0227519e-13),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
