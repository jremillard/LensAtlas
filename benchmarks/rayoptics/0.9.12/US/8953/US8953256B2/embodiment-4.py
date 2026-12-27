"""US8953256B2/embodiment-4: miniature camera lens, 5 elements, 4.109 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.109 / 2.25
HALF_FIELD = 34.48

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.808, 0.615, (1.5346, 56.16)),  # 1
    (-4.609, 0.095, None),  # 2: stop
    (-2.076, 0.28, (1.6355, 23.91)),
    (-87.898, 0.1, None),
    (1.406, 0.28, (1.6142, 25.58)),  # 5
    (1.609, 0.708, None),
    (-2.478, 0.722, (1.5346, 56.16)),
    (-0.976, 0.08, None),
    (-11.076, 0.684, (1.5094, 55.87)),
    (1.384, 0.3, None),  # 10
    (0.0, 0.3, (1.5168, 64.17)),
    (0.0, 0.836, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.012, -5.78e-02, 2.505e-02, -1.502e-01, 1.673e-01, -1.624e-01, 4.658e-02, 5.975e-03),
    2: (0.0, 2.448e-02, -8.029e-02, 5.694e-02, -6.573e-02, 2.785e-02, 3.498e-02, -2.948e-02),
    3: (0.0, 3.002e-01, -3.513e-01, 3.154e-01, 7.534e-02, -4.532e-01, 4.776e-01, -1.833e-01),
    4: (0.0, -4.328e-03, 1.188e-02, 1.635e-02, -1.876e-02, 7.223e-02, -4.961e-02, -7.962e-03),
    5: (0.0, -3.046e-01, 1.13e-01, -3.387e-01, 4.984e-01, -2.574e-01, 2.891e-02, -3.298e-03),
    6: (0.0, -1.14e-02, -2.656e-01, 2.227e-01, 2.344e-02, -9.681e-02, 3.905e-02, -3.637e-03),
    7: (0.0, 2.716e-02, 3.535e-03, -3.212e-02, 1.371e-01, -1.822e-01, 1.072e-01, -2.633e-02),
    8: (-0.6298, 2.634e-01, -1.899e-01, 1.494e-01, -3.422e-02, 5.142e-04, -2.245e-03, 9.654e-04),
    9: (0.0, -5.718e-02, 9.631e-03, 1.923e-02, -1.11e-02, 2.512e-03, -2.32e-04, 2.206e-06),
    10: (-8.78, -8.874e-02, 4.786e-02, -2.236e-02, 7.197e-03, -1.491e-03, 1.763e-04, -9.006e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 4: 7}  # number: front surface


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
