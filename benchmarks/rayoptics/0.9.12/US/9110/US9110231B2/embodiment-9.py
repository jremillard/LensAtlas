"""US9110231B2/embodiment-9: camera lens, 9 elements, 1 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1 / 2.08
HALF_FIELD = 42.8528

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.7491, 0.0601, (1.80139, 45.4)),  # 1
    (0.6546, 0.3623, None),
    (-36.8291, 0.0515, (1.58913, 61.3)),
    (1.0142, 0.0043, None),
    (0.9005, 0.307, (1.99537, 28.5)),  # 5
    (-1.3963, 0.0515, (1.97805, 20.8)),
    (4.2045, 0.0586, (1.99537, 29.1)),
    (-29.5201, 0.3146, None),
    (0.0, 0.2665, None),  # 9: stop
    (-1.4339, 0.0473, (1.98775, 20.7)),  # 10
    (13.0135, 0.0088, None),
    (-18.8711, 0.3746, (1.76004, 48.6)),
    (-0.8531, 0.0043, None),
    (-5.9366, 0.3026, (1.78967, 47.1)),
    (-0.8692, 0.0666, None),  # 15
    (3.7765, 0.0515, (1.76108, 26)),
    (1.3006, 1.405121, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -9.55427e-02, 3.43777e-01, -4.4557e+00, 1.55699e+01, -2.65335e+01),
    10: (0.0, -1.32383e+00, 1.84372e+00, -6.54946e+01, 4.24955e+02, -1.62907e+03),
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
