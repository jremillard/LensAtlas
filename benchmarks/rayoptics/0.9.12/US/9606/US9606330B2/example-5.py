"""US9606330B2/example-5: camera lens, 7 elements, 27.81 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 27.81 / 2.88
HALF_FIELD = 27.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.053, 0.8, (1.5927, 35.3)),  # 1
    (6.457, 3.04, (1.883, 40.8)),
    (30.578, 2.14, None),
    (0.0, 2.44, None),  # 4: stop
    (-9.548, 0.7, (1.5927, 35.3)),  # 5
    (15.87, 2.86, (1.72916, 54.7)),
    (-11.381, 0.6, None),
    (-11.898, 2.8, (1.58313, 59.5)),
    (-20.798, 4.39, None),
    (-18.45, 1.52, (1.80518, 25.4)),  # 10
    (-64.769, 0.2, None),
    (100.01, 4.27, (1.90366, 31.3)),
    (-29.001, 6.0, None),
    (0.0, 2.8, (1.5168, 64.2)),
    (0.0, 3.426442, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (-1.0, 7.0620023e-03, -1.7499231e-02, 2.2378175e-02, -1.5275947e-02, 3.1350874e-03, 2.6653708e-03, -1.9393091e-03, 2.599842e-04, 1.7720892e-04, -6.8579204e-05, -9.9188983e-07, 4.5920468e-06, -6.0414099e-07, -1.0345902e-07, 2.8011243e-08, -2.2694472e-10, -4.0009448e-10, 2.8985323e-11),
    9: (-1.0, 6.3586846e-03, -1.1023944e-02, 9.6878003e-03, -3.9913235e-03, -1.1999457e-04, 8.1445734e-04, -2.8017275e-04, -3.9636577e-06, 2.3185531e-05, -4.0771733e-06, -5.2082735e-07, 2.3298727e-07, -1.1418578e-08, -4.3437939e-09, 5.8129007e-10, 1.3062657e-11, -6.2155182e-12, 3.0227519e-13),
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
