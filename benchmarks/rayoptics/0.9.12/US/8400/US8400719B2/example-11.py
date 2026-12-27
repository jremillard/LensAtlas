"""US8400719B2/example-11: camera lens, 9 elements, 16.479 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 16.479 / 1.43
HALF_FIELD = 33.9723

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.3758, 2.2037, (1.883, 40.8)),  # 1
    (52.2556, 0.2, None),
    (36.8613, 1.0, (1.4971, 81.6)),
    (10.4848, 9.0304, None),
    (0.0, 6.435, None),  # 5: stop
    (-11.3495, 0.7, (1.49461, 28.1)),
    (149.0943, 0.01, (1.56732, 42.8)),
    (149.0943, 3.0202, (1.93953, 45.2)),
    (-20.9522, 0.2, None),
    (24.5332, 4.9859, (1.87406, 46.8)),  # 10
    (-28.9302, 0.01, (1.56732, 42.8)),
    (-28.9302, 0.7, (1.45242, 27.2)),
    (16.5643, 2.3126, None),
    (35.2817, 2.692, (1.58065, 63)),
    (-38.9579, 16.497171, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, 2.71431e-05, -5.5361e-07, 2.21037e-08, -2.31008e-10, 0.0, 1.78865e-14),
    14: (0.0, 1.34513e-05, -1.45457e-07, 1.79969e-09, 2.18279e-11, -4.62803e-13, 0.0),
    15: (13.2446, 1.18483e-04, -3.38852e-07, 1.29101e-08, -5.93769e-11, -3.58767e-13, 3.42944e-15),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
