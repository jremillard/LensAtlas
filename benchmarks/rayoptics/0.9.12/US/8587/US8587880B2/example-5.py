"""US8587880B2/example-5: camera lens, 8 elements, 23.45 mm, f/2.05. RayOptics 0.9.12.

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
EPD = 23.45 / 2.05
HALF_FIELD = 31.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.42, 0.91, (1.84666, 23.8)),  # 1
    (7.329, 2.76, (1.883, 40.8)),
    (13.04, 1.3, None),
    (0.0, 1.25, None),  # 4: stop
    (15.81, 1.7, (1.83481, 42.7)),  # 5
    (23.25, 1.32, None),
    (-16.9, 0.91, (1.5927, 35.3)),
    (11.56, 4.96, (1.883, 40.8)),
    (-18.04, 0.5, None),
    (888.56, 2.5, (1.6935, 53.2)),  # 10
    (24.99, 3.72, None),
    (-12.5, 1.1, (1.92286, 18.9)),
    (-20.56, 0.2, None),
    (42.06, 3.17, (1.883, 40.8)),
    (615.4, 2.8, None),  # 15
    (0.0, 2.33, (1.5168, 64.2)),
    (0.0, 0.715617, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    10: (-1.0, -3.3901719e-04, -2.742077e-04, -1.2706151e-04, 2.8192771e-05, -2.574088e-06, -1.0321955e-07, 7.4809013e-09, 1.8672494e-09, 2.0288672e-10, 9.3873155e-12, -1.281268e-12, -3.6673512e-13, -5.2833973e-14, -4.6366043e-15, -9.4532187e-17, 8.8707068e-17, 2.3868544e-17, -9.7150531e-19),
    11: (-1.0, -1.083455e-03, 1.388129e-03, -1.4949587e-03, 6.8663603e-04, -1.7544353e-04, 2.2965022e-05, -1.2476081e-06, 1.7590763e-07, -6.3143435e-08, 5.2070299e-09, 6.6798868e-10, -9.4591369e-11, -3.2258211e-12, 5.9831308e-13, 2.3277621e-14, -1.1840302e-15, -3.5026e-16, 1.8860737e-17),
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
