"""US10095006B2/embodiment-4: camera lens, 5 elements, 13.466 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 13.466 / 1.6
HALF_FIELD = 20.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.751, None),  # 1: stop
    (5.380806149, 1.388, (1.565, 58)),
    (6.656398443, 0.645, None),
    (5.595748755, 1.928, (1.565, 58)),
    (-75.17370925, 0.104, None),  # 5
    (8.231504704, 1.386, (1.661, 20.4)),
    (3.162120699, 3.658, None),
    (29.90494337, 2.163, (1.607, 26.6)),
    (-7.658827876, 0.802, None),
    (-12.2979467, 0.867, (1.565, 54.5)),  # 10
    (13.61188357, 0.1, None),
    (0.0, 0.2, (1.517, 64.13)),
    (0.0, 1.758, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.02162819, -5.00794e-04, -6.151657e-06, -1.23202e-07, -2.266114e-08),
    3: (-0.1554548, -1.554061e-03, -2.490223e-05, 4.811365e-07, 1.322054e-08),
    4: (0.3695729, -4.085276e-04, -4.059631e-05, 5.67392e-07, 2.448731e-08),
    5: (50.0, 2.927118e-03, -1.27289e-04, 9.32607e-06, -2.136797e-07),
    6: (-6.568906, -3.021159e-03, 1.470998e-04, -1.687507e-06, -8.395733e-08),
    7: (-0.2574262, -8.889925e-03, 5.421101e-04, -3.604958e-05, 1.04134e-06),
    8: (5.755016, -1.151574e-03, -3.324056e-05, -4.834292e-06, -5.302946e-08),
    9: (-0.05186804, 5.499917e-04, -3.283574e-05, -6.661406e-06, 2.014446e-07),
    10: (4.821064, -3.91183e-03, 2.89809e-04, -1.763684e-05, 4.412755e-07),
    11: (-50.0, -3.651049e-03, 5.083133e-05, -2.342635e-06, 2.804506e-08),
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
