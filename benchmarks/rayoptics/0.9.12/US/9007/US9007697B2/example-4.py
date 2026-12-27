"""US9007697B2/example-4: zoom lens, 5 elements, 7.57 to 21.39 mm, f/4.2 to 6.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d11
    1: (7.57, 4.2, 21.74, 7.54),
    2: (21.39, 6.24, 2.39, 21.5),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-7.8925582, 1.0134712e-03, -2.5372115e-04, 7.5804235e-05, 1.2778441e-05, -5.6581202e-06, -6.2990711e-07, 2.5344901e-07, 5.478482e-09, -5.2219884e-09, 3.252143e-10),
    2: (-0.4393855, -4.2717211e-04, 1.2593049e-03, -6.7904394e-04, 2.2054081e-04, -2.9489165e-05, -9.4991526e-07, 2.5950034e-07, 2.4237174e-08, 4.7692548e-09, -1.1691669e-09),
    4: (-0.9359739, 3.460104e-04, -4.1702007e-04, 2.5907829e-04, -6.6791139e-05, 2.160709e-06, 1.6302199e-06, -8.8859148e-08, -1.631067e-08, -2.6217261e-09, 5.3169108e-10),
    6: (-7.4155017, -7.5831588e-04, 1.9278126e-03, -7.3363678e-04, 1.5426968e-04, 1.9155313e-05, -3.7003234e-06, -4.8140372e-06, 1.0051357e-06, 0.0, 0.0),
    8: (-9.3998807, 2.9911714e-03, -8.4109842e-04, 5.7593331e-04, -2.2765784e-04, -6.5139697e-05, 5.3001996e-06, 1.3819953e-05, -2.1630409e-06, 0.0, 0.0),
    9: (-2.3677162, 2.8487763e-03, 5.4263721e-04, 1.2404501e-04, -2.7681668e-04, -2.8270192e-05, 1.1574456e-05, 7.2262467e-06, -6.2745081e-07, 0.0, 0.0),
    10: (-1.620424, 2.7245717e-03, -4.8677068e-05, -1.4216808e-04, -7.2701757e-06, -5.6185952e-06, -1.1731585e-06, -1.3942546e-06, 1.330194e-06, 0.0, 0.0),
    11: (-2.6144219, 2.4121701e-03, -9.0836913e-04, 8.9380592e-05, 2.2493087e-06, -1.0357215e-05, -2.4882905e-06, 5.5156441e-07, 4.9104774e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1876.4986, 1.7, (1.6935, 53.2)),  # 1
        (6.3473, 2.95, None),
        (9.5225, 2.36, (1.61, 24.8)),
        (19.808, d4, None),
        (0.0, 0.77, None),  # 5: stop
        (9.4426, 3.17, (1.618, 63.3)),
        (-21.2996, 0.25, None),
        (55.6927, 0.91, (1.68, 21)),
        (11.5511, 3.27, None),
        (-12.2857, 1.47, (1.53389, 56)),  # 10
        (-8.1755, d11, None),
        (0.0, 0.91, (1.5168, 64.2)),
        (0.0, 8.44, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
