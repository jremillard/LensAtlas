"""US10007087B2/embodiment-3: miniature camera lens, 3 elements, 3.042 mm, f/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.042 / 1
HALF_FIELD = 37.4961

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.572235254, 4.422, (1.661, 20.4)),  # 1
    (1.389780376, 2.462, None),
    (0.0, 0.263, None),  # 3: stop
    (5.854026839, 2.18, (1.565, 58)),
    (-3.669977056, 1.627, None),  # 5
    (3.24157329, 2.704, (1.565, 58)),
    (-4.387987585, 0.45, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 0.276, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.14078, 1.402777e-03, 8.844244e-05, -3.695863e-06, 1.07347e-07),
    2: (-0.4163562, 9.355906e-03, 6.981563e-03, -3.257234e-03, 5.055913e-04),
    4: (2.243458, -6.718266e-03, 3.472609e-04, -1.634261e-06, -2.329765e-06),
    5: (-0.9109933, -6.110447e-03, 4.811993e-04, -4.461151e-05, 5.917466e-06),
    6: (-0.6634212, -3.53894e-03, 6.276062e-04, -1.772921e-05, -1.470435e-06),
    7: (-14.35101, 1.950009e-02, -1.704415e-03, 3.281701e-04, -1.773856e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
