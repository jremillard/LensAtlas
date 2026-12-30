# Ultra wide-angle camera lens, 8 elements, 1.5 mm

- lens: US12717151B2/embodiment-6
- source: US12717151B2
- example: Embodiment 6, second optical system, in text.md
- type: ultra wide-angle camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.5
- f_number: not given
- half_field_deg: 107
- wavelength_um: 0.5876
- reading: AI

## Description

A ultra wide-angle camera lens by Zhejiang Sunny Optics from the patent "Virtual reality apparatus".
It has 8 elements and 14 aspheric surfaces. The focal length is 1.5 mm, with a half field of 107
degrees. It is the camera of a headset and looks at the surroundings.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4750 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter 1.43.
- Half field: 107 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.2555 | 0.546 | 1.62 / 60.3 | element 1 |
| 2 | 3.2169 | 2.2736 | air |  |
| 3 | -14.7991 | 0.3289 | 1.54 / 56.11 | element 2, asphere |
| 4 | 1.7621 | 0.1378 | air | asphere |
| 5 | 3.0418 | 0.7499 | 1.67 / 19.24 | element 3, asphere |
| 6 | 10.4692 | 0.911 | air | asphere |
| 7 | infinity | 0.1797 | air | stop |
| 8 | -21.4929 | 1.4805 | 1.54 / 56.11 | element 4, asphere |
| 9 | -2.5245 | 0.1033 | air | asphere |
| 10 | 4.8585 | 1.9123 | 1.69 / 53.15 | element 5, asphere |
| 11 | -6.8589 | 0.1153 | air | asphere |
| 12 | -2.0548 | 0.2997 | 1.67 / 19.24 | element 6, asphere |
| 13 | 124.146 | 0.0564 | air | asphere |
| 14 | 3.4991 | 1.1342 | 1.54 / 56.11 | element 7, asphere |
| 15 | -17.0068 | 0.073 | air | asphere |
| 16 | 1.6045 | 0.9848 | 1.54 / 56.11 | element 8, asphere |
| 17 | 3.0975 | 0.7884 | air | asphere |
| 18 | infinity | 0.2205 | 1.52 / 64.17 | plane plate |
| 19 | infinity | 0.5145 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 5.8675 | -2.6749E-02 | 6.2251E-02 | -7.7864E-02 | 6.7573E-02 | -4.1146E-02 | 1.7914E-02 | -5.6644E-03 | 1.3116E-03 | -2.2218E-04 | 2.7211E-05 | -2.3446E-06 | 1.3477E-07 | -4.6393E-09 | 7.2328E-11 |
| 4 | -0.1816 | -1.4769E-01 | 8.2606E-01 | -4.3203E+00 | 1.5016E+01 | -3.5258E+01 | 5.729E+01 | -6.5814E+01 | 5.4174E+01 | -3.2046E+01 | 1.3498E+01 | -3.9473E+00 | 7.6114E-01 | -8.6959E-02 | 4.4554E-03 |
| 5 | 1.4952 | -1.389E-02 | 2.1753E-01 | -1.3371E+00 | 5.2712E+00 | -1.3693E+01 | 2.4185E+01 | -2.9833E+01 | 2.6163E+01 | -1.6406E+01 | 7.3019E+00 | -2.2521E+00 | 4.575E-01 | -5.5034E-02 | 2.968E-03 |
| 6 | 52.7511 | 8.5792E-02 | -5.163E-01 | 4.5106E+00 | -2.3976E+01 | 8.4988E+01 | -2.0949E+02 | 3.6838E+02 | -4.6808E+02 | 4.3048E+02 | -2.8362E+02 | 1.3042E+02 | -3.9725E+01 | 7.1993E+00 | -5.8744E-01 |
| 8 | -99.9 | 8.7268E-03 | -4.833E-02 | 5.6934E-02 | 2.497E-01 | -1.1762E+00 | 2.3559E+00 | -2.8079E+00 | 2.1497E+00 | -1.0694E+00 | 3.3482E-01 | -6.001E-02 | 4.6983E-03 | 0 | 0 |
| 9 | 0.1256 | -2.1471E-02 | 5.9646E-02 | -1.1876E-01 | 1.5943E-01 | -1.3865E-01 | 7.7516E-02 | -2.6882E-02 | 5.1372E-03 | -3.0093E-04 | -5.8114E-05 | 8.1526E-06 | 0 | 0 | 0 |
| 10 | 0.5607 | -2.3598E-02 | 4.6178E-02 | -8.9381E-02 | 1.2384E-01 | -1.2021E-01 | 8.3664E-02 | -4.2371E-02 | 1.5696E-02 | -4.2353E-03 | 8.1998E-04 | -1.1046E-04 | 9.7787E-06 | -5.081E-07 | 1.1638E-08 |
| 11 | -0.3928 | -3.7354E-02 | -1.0424E-01 | 4.5855E-01 | -8.0838E-01 | 7.8769E-01 | -4.4831E-01 | 1.3524E-01 | -4.145E-03 | -1.4052E-02 | 6.2113E-03 | -1.3995E-03 | 1.8528E-04 | -1.3733E-05 | 4.426E-07 |
| 12 | -1.0289 | 3.1022E-02 | 1.1025E-01 | -2.4027E-02 | -2.2594E-01 | 3.0995E-01 | -1.6801E-01 | 1.6398E-02 | 3.1691E-02 | -2.1368E-02 | 7.0936E-03 | -1.4278E-03 | 1.7714E-04 | -1.2539E-05 | 3.8951E-07 |
| 13 | 99.9 | 4.7382E-03 | 5.5811E-02 | 1.3894E-02 | -1.7974E-01 | 3.0399E-01 | -2.9404E-01 | 1.9105E-01 | -8.774E-02 | 2.8919E-02 | -6.8064E-03 | 1.1168E-03 | -1.2136E-04 | 7.8476E-06 | -2.2855E-07 |
| 14 | 0.2175 | 1.5023E-02 | -2.1134E-01 | 4.2561E-01 | -5.4612E-01 | 4.9482E-01 | -3.2654E-01 | 1.5918E-01 | -5.7514E-02 | 1.5317E-02 | -2.9607E-03 | 4.0335E-04 | -3.668E-05 | 1.9975E-06 | -4.927E-08 |
| 15 | -14.6505 | 1.3551E-01 | -5.0301E-01 | 8.1048E-01 | -8.7161E-01 | 6.7731E-01 | -3.9027E-01 | 1.6857E-01 | -5.4689E-02 | 1.3249E-02 | -2.3589E-03 | 2.9929E-04 | -2.5579E-05 | 1.3181E-06 | -3.0896E-08 |
| 16 | -1.3164 | 7.1887E-02 | -3.1336E-01 | 4.4883E-01 | -4.1781E-01 | 2.7294E-01 | -1.2871E-01 | 4.4455E-02 | -1.1303E-02 | 2.1061E-03 | -2.8333E-04 | 2.6709E-05 | -1.669E-06 | 6.192E-08 | -1.029E-09 |
| 17 | -0.2679 | 7.4397E-02 | -1.129E-01 | 9.6392E-02 | -7.7573E-02 | 5.5481E-02 | -3.128E-02 | 1.3131E-02 | -4.0191E-03 | 8.8664E-04 | -1.3887E-04 | 1.5025E-05 | -1.066E-06 | 4.4582E-08 | -8.325E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.5 | mm | 0.03 | printed | Table 16 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 4750 mm | 0.5145 | mm | 0.05 | printed | Table 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal lengths of all eight elements in Table 16; the ones from this table
  agree within about 1 percent. The indices have only two decimals and seem to be cut off, not
  rounded (the same plastic is 1.546 elsewhere in the patent and 1.54 here). That makes the focal
  length about 1 percent longer than printed and moves the image by 0.03 to 0.04 mm.
- The first optical systems of the patent (Embodiments 1 to 4, folded headset eyepieces) are not in
  LensAtlas: their aspheric terms are given for a scaled height, and the text does not say the
  scale.
- The table is sharp to about 60 degrees off the axis. Rays from further out miss or blur,
  although the patent prints a field of 214 degrees. The aspheres of surfaces 4 to 6 and 8 have
  terms up to the power of 30 that cancel each other. They are printed with five digits, and the
  surface turns over just outside the used part.
- The table was read by an AI from the text of the patent and traced before it was taken.
