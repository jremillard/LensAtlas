"""US8441739B2/example-3: camera lens, 20 elements, 71.4 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 71.4 / 4.1
HALF_FIELD = 17.233

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (166.299, 3.1, (1.48749, 70.4)),  # 1
    (875.3645, 1.5, None),
    (152.4026, 2.0, (1.90366, 31.27)),
    (83.2796, 5.9, (1.49782, 82.52)),
    (-295.6182, 0.1, None),  # 5
    (67.8904, 5.0, (1.49782, 82.52)),
    (445.0552, 1.5, None),
    (252.9956, 2.0, (1.638731, 56.93)),
    (140.7312, 1.95, None),
    (-1759.9066, 1.45, (1.8208, 42.6)),  # 10
    (42.2575, 4.0493, None),
    (-69.0136, 1.25, (1.603001, 65.46)),
    (40.184, 3.8171, (1.84666, 23.78)),
    (-276.1554, 1.1764, None),
    (-62.0184, 1.25, (1.772499, 49.61)),  # 15
    (469.7053, 20.437, None),
    (281.3799, 5.5016, (1.719995, 50.23)),
    (-32.3692, 1.4, (1.90366, 31.27)),
    (-66.3391, 20.686, None),
    (0.0, 0.4, None),  # 20: stop
    (50.0344, 5.0, (1.804, 46.57)),
    (3065.4479, 0.3, None),
    (34.9606, 5.5, (1.49782, 82.52)),
    (-144.0312, 1.997, (1.90366, 31.27)),
    (40.4149, 14.55, None),  # 25
    (0.0, 2.4, None),
    (97.9375, 4.1737, (1.805181, 25.43)),
    (-42.1393, 1.2, (1.603112, 60.67)),
    (67.8195, 4.0, None),
    (-198.3164, 1.2, (2.00069, 25.45)),  # 30
    (62.5639, 0.9, None),
    (0.0, 2.0016, None),
    (84.5408, 4.6, (1.58913, 61.16)),
    (-84.5408, 0.7, None),
    (71.0475, 5.0, (1.712995, 53.88)),  # 35
    (-71.0472, 5.7414, None),
    (-42.5291, 2.04, (1.834, 37.16)),
    (-165.3314, 64.014811, None),
]

ASPHERES = {  # surface: K, A4, A6
    11: (0.4043, -5.202e-07, -5.3306e-10),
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
