"""US8896941B2/table-4: camera lens, 6 elements, 35.9 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 35.9 / 1.85
HALF_FIELD = 22.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (115.219, 1.4, (1.58913, 61.18)),  # 1
    (26.7689, 9.51, None),
    (29.8387, 4.91, (1.804, 46.58)),
    (703.4539, 0.1, None),
    (21.2098, 4.32, (1.84666, 23.78)),  # 5
    (15.9246, 5.69, None),
    (0.0, 13.349, None),  # 7: stop
    (-13.6299, 1.46, (1.84666, 23.78)),
    (-73.5907, 0.15, None),
    (-87.6775, 5.91, (1.74443, 49.55)),  # 10
    (-18.4345, 0.1, None),
    (601.1271, 4.87, (1.804, 46.58)),
    (-29.809, 37.3663, None),
    (0.0, 1.5, (1.51633, 64.15)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -1.7876e-05, 3.0218e-08, -2.3459e-11),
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
