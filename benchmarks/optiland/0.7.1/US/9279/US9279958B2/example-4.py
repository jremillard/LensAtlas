"""US9279958B2/example-4: miniature camera lens, 6 elements, 2.921 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.921 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-12.35454, 0.96131, (1.54488, 54.87)),  # 1
    (5.50255, 1.09209, None),
    (4.69542, 0.51366, (1.63361, 23.62)),
    (11.88936, 1.13439, None),
    (INF, 0.1, None),  # 5: stop
    (2.54917, 0.98723, (1.54488, 54.87)),
    (-2.56138, 0.25093, None),
    (-3.93083, 0.48257, (1.63361, 23.62)),
    (4.5216, 0.45662, None),
    (-7.77892, 1.5518, (1.54488, 54.87)),  # 10
    (-0.75734, 0.10181, None),
    (-10.51498, 0.62726, (1.54488, 54.87)),
    (0.91034, 0.63328, None),
    (INF, 0.5, (1.51633, 64.14)),
    (INF, 0.25474, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-0.1459058, 8.0207508e-04, 5.6026373e-02, -7.2084578e-02, 1.2077554e-01, -1.4497679e-01, 1.0277291e-01, -4.3713502e-02, 1.1059782e-02, -1.5337514e-03, 8.9553153e-05),
    2: (-0.08717551, 3.4146976e-02, 1.8030773e-02, -1.3791462e-01, 6.1758461e-01, -9.9541642e-01, 7.705726e-01, -2.6856525e-01, -8.3787747e-04, 2.6770876e-02, -5.2535697e-03),
    3: (-1.99994464, -1.1134476e-02, 1.7530644e-01, -4.6716838e-01, 1.5123395e+00, -3.2740003e+00, 4.3636825e+00, -3.5722991e+00, 1.7305225e+00, -4.5696147e-01, 5.153855e-02),
    4: (-1.65870058, -1.7290724e-02, 2.2157898e-01, -5.8565737e-01, 1.732086e+00, -3.8722533e+00, 5.890053e+00, -5.8281174e+00, 3.52287e+00, -1.1818384e+00, 1.7009325e-01),
    6: (1.7437121, -2.7179291e-03, 1.1043048e-01, -1.0324743e+00, 6.3180784e+00, -2.3544513e+01, 5.5316108e+01, -8.2821727e+01, 7.6588298e+01, -3.9846726e+01, 8.8962665e+00),
    7: (-6.4907334, -8.7839452e-03, 3.8551491e-01, -5.15747e+00, 2.9463587e+01, -9.7848913e+01, 2.0135991e+02, -2.6112721e+02, 2.0776243e+02, -9.2662734e+01, 1.7742904e+01),
    8: (4.897952, 1.4021379e-02, -1.6377736e-01, -8.0226712e-01, 5.6852088e+00, -1.9390695e+01, 3.8201692e+01, -4.5661784e+01, 3.2359974e+01, -1.2346533e+01, 1.9519746e+00),
    9: (-2.0549799, -1.3881423e-02, -3.2567858e-02, -3.8739349e-01, 1.851188e+00, -5.5290465e+00, 1.0291932e+01, -1.2000835e+01, 8.630333e+00, -3.5306416e+00, 6.3467454e-01),
    10: (0.7478891, 1.2536356e-02, -3.2144087e-03, -1.3316388e-01, 3.4238614e-01, -3.0440304e-01, -1.5150609e-01, 3.6371443e-01, -1.8061772e-01, 2.0716889e-02, 3.2257002e-04),
    11: (-3.4196285, 4.8875672e-02, 1.9716303e-01, -2.1991887e+00, 7.1323843e+00, -1.3981884e+01, 1.7775835e+01, -1.4621744e+01, 7.4916968e+00, -2.1737092e+00, 2.7311118e-01),
    12: (3.8525922, 1.4709891e-01, -1.0135223e-01, 2.6740513e-01, -1.0442615e+00, 1.5931959e+00, -1.3820134e+00, 7.5653008e-01, -2.5597362e-01, 4.8420159e-02, -3.8973488e-03),
    13: (-6.6243804, 9.8260267e-02, -1.8215512e-01, 1.8223576e-01, -3.4619561e-01, 4.480925e-01, -3.5540698e-01, 1.7945885e-01, -5.6684048e-02, 1.0248363e-02, -8.1024818e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9279958B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
