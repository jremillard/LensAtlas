"""US7432974B2/table-3: camera lens, 6 elements, 4.418 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.418 / 2.4
HALF_FIELD = 40.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number) or index
    (13.255, 0.9, (1.60311, 60.64)),  # 1
    (7.0317, 1.0, None),
    (12.0, 0.8, (1.56384, 60.67)),
    (4.9103, 4.6372, None),
    (7.9159, 1.1424, (1.84666, 23.78)),  # 5
    (0.0, 0.5, None),
    (0.0, 1.8751, None),  # 7: stop
    (-3.7652, 1.0, (1.80518, 25.42)),
    (8.7546, 2.1667, (1.72916, 54.68)),
    (-4.8805, 0.15, None),  # 10
    (10.0186, 2.2298, (1.56384, 60.67)),
    (-8.4667, 2.3588, None),
    (0.0, 1.9, (1.51633, 64.14)),
    (0.0, 0.8, (1.51633, 64.14)),
    (0.0, 1.2, None),  # 15
    (0.0, 0.75, (1.48749, 70.23)),
    (0.0, 1.22, None),
    (0.0, -0.0, 1.61541),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.1698e-04, 6.1083e-05, -4.6332e-06, -1.4286e-07),
    11: (0.0, -1.0432e-03, -2.9351e-05, 4.2352e-06, -1.8071e-07),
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
    sm.add_surface(
        [radius, thickness, *(glass if isinstance(glass, tuple) else [glass] if glass else [])]
    )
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


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl / 1.61541}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
