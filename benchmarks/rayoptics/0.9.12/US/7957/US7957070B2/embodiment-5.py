"""US7957070B2/embodiment-5: zoom lens, 6 elements, 4.41 to 20.77 mm, f/2.51 to 6.09. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (4.41, 2.51, 15.782, 4.6, 2.013),
    2: (9.57, 3.59, 5.332, 9.75, 2.349),
    3: (20.77, 6.09, 0.88, 21.886, 1.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (20.0, -3.82228e-04, 1.611e-05, -2.86224e-07, 1.83919e-09),
    2: (-0.630061, -1.87645e-04, 4.09565e-06, 9.01119e-07, -2.0778e-08),
    3: (0.582719, 4.08756e-05, -1.05486e-05, 3.81277e-07, -5.90413e-09),
    6: (0.742552, -1.88762e-03, -1.08777e-04, -1.38619e-06, -1.22583e-06),
    7: (-18.9121, -1.03424e-03, -5.42931e-05, -6.62005e-06, -4.42598e-07),
    11: (-20.0, -2.23021e-04, -1.91394e-05, 2.70836e-06, -5.95498e-08),
    12: (4.10525, 5.73254e-04, -5.25225e-05, 4.53761e-06, -8.8555e-08),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (51.004, 1.0, (1.85135, 40.105)),  # 1
        (5.314, 1.785, None),
        (9.137, 1.561, (2.00178, 19.3)),
        (15.749, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (6.0, 1.598, (1.58247, 56.335)),
        (-15.365, 0.1, None),
        (8.026, 1.533, (1.87104, 41.305)),
        (-9.264, 0.4, (1.71899, 28.695)),
        (3.497, d10, None),  # 10
        (70.076, 1.638, (1.69362, 50.541)),
        (-13.716, d12, None),
        (0.0, 0.3, (1.5168, 64.198)),
        (0.0, 0.72, None),
        (0.0, 0.5, (1.56883, 56.044)),  # 15
        (0.0, 0.6, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
