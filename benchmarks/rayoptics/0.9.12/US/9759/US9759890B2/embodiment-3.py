"""US9759890B2/embodiment-3: miniature camera lens, 5 elements, 3.47 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.47 / 2.05
HALF_FIELD = 41.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.25, None),  # 1: stop
    (1.39812, 0.553, (1.5441, 56.12)),
    (26.84025, 0.062, None),
    (-5.70998, 0.229, (1.651, 21.51)),
    (17.13039, 0.266, None),  # 5
    (11.3351, 0.231, (1.651, 21.51)),
    (11.3963, 0.434, None),
    (-4.83846, 0.651, (1.5441, 56.12)),
    (-1.11885, 0.436, None),
    (-2.44809, 0.3, (1.5441, 56.12)),  # 10
    (1.94609, 0.4, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.343, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.050293, -1.6648e-02, 2.0914e-02, -8.3964e-02, 2.2871e-02, 3.6796e-02, 2.4713e-02, -1.2102e-01),
    3: (0.0, -2.3587e-02, -1.3028e-02, 8.6541e-02, -1.3371e-01, -1.1902e-01, 7.9135e-03, 8.3475e-02),
    4: (0.0, 6.7753e-02, 5.6707e-02, 7.9329e-03, -4.0681e-02, -8.4743e-02, -7.1399e-02, 1.4226e-01),
    5: (-744.81, 7.4241e-02, 2.3237e-02, -3.4108e-02, 7.7844e-02, -8.7183e-02, -4.8408e-02, 7.1656e-02),
    6: (-172.88, -2.4808e-01, -3.4336e-02, -1.0686e-01, 1.8882e-02, 2.537e-01, 2.4159e-01, -2.6507e-01),
    7: (116.3, -1.9963e-01, -4.9787e-02, 1.4629e-02, 4.3659e-02, 3.9021e-02, 4.1244e-02, 3.4483e-02),
    8: (8.3073, -3.6356e-03, -1.481e-02, -3.1525e-02, 6.5819e-03, 4.2367e-03, 5.9461e-04, -1.283e-03),
    9: (-3.9564, -7.6679e-02, 8.042e-02, -3.6601e-02, 7.4974e-03, -3.5697e-04, 3.9863e-04, -2.3187e-04),
    10: (-3.0811, -4.5194e-02, 1.2486e-02, 7.3211e-04, -2.3459e-04, -8.4529e-06, -6.1302e-06, 1.3923e-06),
    11: (-18.602, -5.9358e-02, 1.6922e-02, -4.2148e-03, 5.1034e-04, -3.2042e-05, -5.0741e-07, 2.8955e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
