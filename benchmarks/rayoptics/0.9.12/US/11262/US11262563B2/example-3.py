"""US11262563B2/example-3: camera lens, 8 elements, 23.67 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 23.67 / 2.06
HALF_FIELD = 30.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.74042, 0.53, (1.74077, 27.79)),  # 1
    (13.06075, 2.4, (1.883, 39.22)),
    (58.74897, 1.8, None),
    (0.0, 6.886, None),  # 4: stop
    (-11.08523, 0.52, (1.76182, 26.52)),  # 5
    (27.36529, 3.8, (1.883, 39.22)),
    (-18.25742, 0.2, None),
    (39.9809, 5.0, (1.8061, 40.73)),
    (-24.10765, 1.252, None),
    (-107.61836, 2.57, (1.5176, 63.5)),  # 10
    (-360.42011, 5.438, None),
    (-11.83321, 0.61, (1.62588, 35.7)),
    (-104.66423, 0.15, None),
    (77.02833, 1.85, (1.762, 40.1)),
    (0.0, 3.203, None),  # 15
    (0.0, 1.3, (1.5168, 64.2)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, -6.1075244e-06, -2.3956172e-09, -9.6168237e-10, -5.6017673e-12, -4.9653673e-14, -6.5135868e-16, 5.3856444e-18, -1.6111486e-19, -2.8157439e-21),
    9: (0.0, 4.3548047e-05, -8.6764879e-08, -1.957976e-11, -8.2242257e-12, -5.1101334e-14, -1.2916471e-16, 4.1126898e-18, -3.1680231e-19, 3.8546092e-22),
    10: (0.0, 8.1886493e-05, 2.4228543e-07, 1.1286575e-09, 7.5974704e-12, 4.4542992e-14, 1.8573354e-16, -5.6130094e-19, -1.4764204e-21, -4.8611564e-22),
    11: (0.0, 4.4600956e-05, 8.6113251e-08, 1.8201452e-09, 5.6895575e-12, 2.7631387e-14, 4.7971052e-16, 6.3299884e-18, 4.264506e-20, -1.5732072e-22),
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
