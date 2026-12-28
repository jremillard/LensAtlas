"""US10095006B2/embodiment-2: miniature camera lens, 5 elements, 8.504 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 8.504 / 1.6
HALF_FIELD = 30.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.826, None),  # 1: stop
    (4.114310798, 0.441, (1.514, 56.8)),
    (3.191384953, 0.48, None),
    (2.847545167, 0.769, (1.565, 58)),
    (6.012172103, 1.285, None),  # 5
    (15.45457339, 0.963, (1.607, 26.6)),
    (3.741714112, 0.343, None),
    (19.85906647, 3.554, (1.565, 58)),
    (-4.019493952, 1.977, None),
    (3.001310069, 1.09, (1.661, 20.4)),  # 10
    (2.224914789, 1.0, None),
    (0.0, 0.2, (1.517, 64.13)),
    (0.0, 1.753, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.2980767, -8.330656e-03, 1.441662e-03, -1.149337e-04, 4.940275e-06),
    3: (-0.07419406, -2.377301e-02, 1.906883e-03, -1.190789e-04, 5.619526e-07),
    4: (-0.1202645, -8.615613e-03, -4.559027e-04, -6.032359e-05, -5.862813e-06),
    5: (2.099998, 1.997061e-03, -7.699118e-04, -1.462758e-04, 7.940893e-06),
    6: (-7.99861, -2.070481e-02, 4.517968e-04, 1.688388e-05, -6.520948e-06),
    7: (-0.07834657, -2.000279e-02, 1.397869e-03, -1.074563e-04, 2.686354e-06),
    8: (11.59122, 2.546548e-04, -2.927964e-04, -2.147114e-05, 1.947516e-06),
    9: (-0.1739382, -2.432716e-03, 5.138644e-04, -3.834529e-05, 1.415586e-06),
    10: (-2.254707, -1.172201e-02, 7.670735e-04, -2.657333e-05, 2.297212e-07),
    11: (-2.599737, -9.404782e-03, 6.160649e-04, -2.559747e-05, 3.863056e-07),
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
